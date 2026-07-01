import { motion } from "framer-motion";
import { FaArrowRight, FaCloudUploadAlt } from "react-icons/fa";
import { Link } from "react-router-dom";

export default function Hero() {
  return (
    <section className="hero">

      <div className="hero-content">

        <motion.h1
          initial={{ opacity: 0, y: 50 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: .8 }}
          className="hero-title"
        >
          AI Candidate
          <br />
          Discovery Platform
        </motion.h1>

        <motion.p
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: .4 }}
          className="hero-description"
        >
          Discover, Rank and Shortlist the best candidates
          using AI, Semantic Search and Intelligent Skill Matching.
        </motion.p>

        <motion.div
          className="hero-buttons"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: .7 }}
        >

          <Link to="/dashboard" className="primary-btn">
            <FaCloudUploadAlt />
            Upload Candidates
          </Link>

          <Link to="/results" className="secondary-btn">
            View Rankings
            <FaArrowRight />
          </Link>

        </motion.div>

      </div>

      <motion.div
        className="hero-image"
        animate={{
          y: [0, -20, 0]
        }}
        transition={{
          duration: 4,
          repeat: Infinity
        }}
      >

        <div className="ai-circle">

          <div className="inner-circle">
            🤖
          </div>

        </div>

      </motion.div>

    </section>
  );
}