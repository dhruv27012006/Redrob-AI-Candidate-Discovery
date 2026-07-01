import {
  FaUserGraduate,
  FaBrain,
  FaChartLine,
  FaStar,
  FaAward,
} from "react-icons/fa";

export default function CandidateDetails({ candidate, onClose }) {

  if (!candidate) return null;

  return (

    <div className="candidate-modal-overlay">

      <div className="candidate-modal">

        <div className="modal-header">

          <h2>

            <FaUserGraduate />

            Candidate Details

          </h2>

          <button onClick={onClose}>✕</button>

        </div>

        <div className="candidate-grid">

          <div className="detail-card">

            <FaAward />

            <h4>Candidate ID</h4>

            <p>{candidate.candidate_id}</p>

          </div>

          <div className="detail-card">

            <FaStar />

            <h4>Rank</h4>

            <p>#{candidate.rank}</p>

          </div>

          <div className="detail-card">

            <FaChartLine />

            <h4>Final Score</h4>

            <p>{candidate.final_score}</p>

          </div>

          <div className="detail-card">

            <FaBrain />

            <h4>Semantic Score</h4>

            <p>{candidate.semantic_score}</p>

          </div>

        </div>

        <div className="feature-scores">

          <h3>Feature Scores</h3>

          <table>

            <tbody>

              {

                Object.entries(candidate.feature_scores).map(

                  ([key,value])=>(

                    <tr key={key}>

                      <td>{key}</td>

                      <td>{value}</td>

                    </tr>

                  )

                )

              }

            </tbody>

          </table>

        </div>

        <div className="recommendation-box">

          <h3>Recommendation</h3>

          <p>{candidate.recommendation}</p>

        </div>

        <div className="reasoning-box">

          <h3>AI Reasoning</h3>

          <p>{candidate.reasoning}</p>

        </div>

      </div>

    </div>

  );

}