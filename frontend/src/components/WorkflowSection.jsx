import { motion } from "framer-motion";
import {
  FaCloudUploadAlt,
  FaFileAlt,
  FaCogs,
  FaBrain,
  FaTrophy,
  FaDownload,
} from "react-icons/fa";

const workflow = [
  {
    icon: <FaCloudUploadAlt />,
    title: "Upload Dataset",
    description: "Upload candidate dataset and job description.",
  },
  {
    icon: <FaFileAlt />,
    title: "Resume Parsing",
    description: "Extract candidate skills, education and experience.",
  },
  {
    icon: <FaCogs />,
    title: "Feature Engineering",
    description: "Generate meaningful candidate features for AI.",
  },
  {
    icon: <FaBrain />,
    title: "Semantic Embeddings",
    description: "Create vector embeddings using Sentence Transformers.",
  },
  {
    icon: <FaTrophy />,
    title: "AI Ranking",
    description: "Calculate similarity scores and rank candidates.",
  },
  {
    icon: <FaDownload />,
    title: "Export Results",
    description: "Download ranked CSV and detailed reports.",
  },
];

export default function WorkflowSection() {
  return (
    <section className="workflow-section">

      <div className="section-title">
        <span>HOW IT WORKS</span>

        <h2>AI Recruitment Pipeline</h2>

        <p>
          Our platform automates the complete candidate
          discovery workflow from resume upload to final ranking.
        </p>
      </div>

      <div className="workflow-container">

        {workflow.map((step, index) => (
          <motion.div
            key={index}
            className="workflow-card"
            initial={{ opacity: 0, y: 70 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.15 }}
            viewport={{ once: true }}
          >
            <div className="workflow-number">
              {index + 1}
            </div>

            <div className="workflow-icon">
              {step.icon}
            </div>

            <h3>{step.title}</h3>

            <p>{step.description}</p>
          </motion.div>
        ))}

      </div>
    </section>
  );
}