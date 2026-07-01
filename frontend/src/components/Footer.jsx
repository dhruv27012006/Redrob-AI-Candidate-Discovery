import { FaGithub, FaLinkedin, FaEnvelope, FaRobot } from "react-icons/fa";
import { Link } from "react-router-dom";

export default function Footer() {
  return (
    <footer className="footer">

      <div className="footer-container">

        <div className="footer-about">

          <div className="footer-logo">

            <FaRobot className="footer-logo-icon" />

            <h2>Redrob AI</h2>

          </div>

          <p>
            AI Powered Candidate Discovery Platform that ranks
            candidates intelligently using NLP, Semantic Search,
            Feature Engineering and Machine Learning.
          </p>

          <h4>Team Nakshatra</h4>

        </div>

        <div className="footer-links">

          <h3>Quick Links</h3>

          <Link to="/">Home</Link>

          <Link to="/dashboard">Dashboard</Link>

          <Link to="/results">Results</Link>

          <Link to="/about">About</Link>

        </div>

        <div className="footer-contact">

          <h3>Connect</h3>

          <a
            href="https://github.com/"
            target="_blank"
            rel="noreferrer"
          >
            <FaGithub />
            GitHub
          </a>

          <a
            href="https://linkedin.com/"
            target="_blank"
            rel="noreferrer"
          >
            <FaLinkedin />
            LinkedIn
          </a>

          <a href="mailto:teamnakshatra@gmail.com">

            <FaEnvelope />

            Email

          </a>

        </div>

      </div>

      <div className="footer-bottom">

        © 2026 Redrob AI Candidate Discovery Platform • Team Nakshatra

      </div>

    </footer>
  );
}