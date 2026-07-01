import { useRef, useState } from "react";

import { motion } from "framer-motion";

import toast from "react-hot-toast";
import { runRanking } from "../services/rankingService";

import {
  FaCloudUploadAlt,
  FaFileAlt,
  FaCheckCircle,
  FaSpinner
} from "react-icons/fa";

export default function UploadBox() {
  const fileInputRef = useRef(null);

  const [selectedFiles, setSelectedFiles] = useState([]);

  const [dragging, setDragging] = useState(false);

  const [loading, setLoading] = useState(false);

  const handleBrowse = () => {
    fileInputRef.current.click();
  };

  const handleFiles = (files) => {
    const fileArray = Array.from(files);

    setSelectedFiles(fileArray);

    toast.success(`${fileArray.length} file(s) selected`);
  };

  const handleDrop = (e) => {
    e.preventDefault();

    setDragging(false);

    handleFiles(e.dataTransfer.files);
  };

  const handleDragOver = (e) => {
    e.preventDefault();

    setDragging(true);
  };

  const handleDragLeave = () => {
    setDragging(false);
  };

  const handleUpload = async () => {

    if (selectedFiles.length === 0) {

        toast.error("Please select candidate files.");

        return;

    }

    try {

        setLoading(true);

        const loadingToast = toast.loading("Running AI Ranking...");

        const result = await runRanking();

        toast.dismiss(loadingToast);

        toast.success(result.message);

        console.log(result);

    }

    catch (error) {

        console.error(error);

        toast.dismiss();

        toast.error(

            error.response?.data?.detail ||

            "Backend Connection Failed"

        );

    }

    finally {

        setLoading(false);

    }

};

  return (
    <section className="upload-section">
      <motion.div
        initial={{ opacity: 0, y: 60 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: .7 }}
        viewport={{ once: true }}
        className={dragging ? "upload-box dragging" : "upload-box"}
        onDrop={handleDrop}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
      >
        <FaCloudUploadAlt className="upload-icon" />

        <h2>Upload Candidate Files</h2>

        <p>
          Drag & Drop your candidate dataset or browse your files.
        </p>

        <div className="button-group">

    <button
        className="browse-btn"
        onClick={handleBrowse}
    >
        Browse Files
    </button>

    <button
        className="upload-btn"
        onClick={handleUpload}
        disabled={loading}
    >

        {
            loading ?

            <>

                <FaSpinner className="spin"/>

                Processing...

            </>

            :

            "Start AI Ranking"

        }

    </button>

</div>

        <input
          ref={fileInputRef}
          type="file"
          multiple
          hidden
          accept=".json,.jsonl,.csv,.docx,.pdf"
          onChange={(e) => handleFiles(e.target.files)}
        />

        {selectedFiles.length > 0 && (
          <div className="file-list">

            <h3>Selected Files</h3>

            {selectedFiles.map((file, index) => (
              <div
                key={index}
                className="file-item"
              >
                <FaFileAlt />

                <span>{file.name}</span>

                <FaCheckCircle className="success-icon" />
              </div>
            ))}

          </div>
        )}
      </motion.div>
    </section>
  );
}