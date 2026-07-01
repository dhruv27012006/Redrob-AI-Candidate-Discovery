import { motion } from "framer-motion";
import {
  FaRobot,
  FaSearch,
  FaChartBar,
  FaFileExport,
} from "react-icons/fa";

const features = [
  {
    icon: <FaRobot />,
    title: "AI Resume Parsing",
    description:
      "Automatically extracts candidate information including skills, education, projects and experience.",
  },
  {
    icon: <FaSearch />,
    title: "Semantic Skill Matching",
    description:
      "Uses sentence embeddings to compare candidate profiles with job requirements intelligently.",
  },
  {
    icon: <FaChartBar />,
    title: "AI Candidate Ranking",
    description:
      "Ranks candidates using multiple weighted parameters instead of simple keyword matching.",
  },
  {
    icon: <FaFileExport />,
    title: "CSV & Report Export",
    description:
      "Download ranked candidates and detailed AI reports in a single click.",
  },
];

export default function FeatureSection() {
  return (
    <section className="feature-section">

      <div className="section-title">

        <span>POWERFUL FEATURES</span>

        <h2>Everything You Need For AI Recruitment</h2>

        <p>
          Redrob AI combines Natural Language Processing,
          Machine Learning and Semantic Search to discover
          the best candidates automatically.
        </p>

      </div>

      <div className="feature-grid">

        {features.map((feature, index) => (

          <motion.div
            key={index}
            className="feature-card"
            initial={{ opacity: 0, y: 70 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.15 }}
            viewport={{ once: true }}
          >

            <div className="feature-icon">
              {feature.icon}
            </div>

            <h3>{feature.title}</h3>

            <p>{feature.description}</p>

          </motion.div>

        ))}

      </div>

    </section>
  );
}