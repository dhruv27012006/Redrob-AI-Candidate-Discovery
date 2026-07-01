import { useEffect, useState } from "react";
import {
  FaDownload,
  FaFileCsv,
  FaMedal,
} from "react-icons/fa";

import {
  getSummary,
  downloadCSV,
  downloadReport,
} from "../services/rankingService";

export default function ResultsTable() {

  const [leaderboard, setLeaderboard] = useState([]);

  const [statistics, setStatistics] = useState({});

  const [loading, setLoading] = useState(true);

  useEffect(() => {

    async function loadResults() {

      try {

        const data = await getSummary();

        setLeaderboard(data.leaderboard);

        setStatistics(data.statistics);

      }

      catch (err) {

        console.error(err);

      }

      finally {

        setLoading(false);

      }

    }

    loadResults();

  }, []);

  if (loading) {

    return (

      <h2 style={{ textAlign: "center" }}>

        Loading Results...

      </h2>

    );

  }

  return (

    <>

      <div className="results-toolbar">

        <button

          className="download-btn"

          onClick={downloadCSV}

        >

          <FaFileCsv />

          Download CSV

        </button>

        <button

          className="download-btn"

          onClick={downloadReport}

        >

          <FaDownload />

          Download Report

        </button>

      </div>

      <div className="results-stats">

        <div className="result-card">

          <h3>Total Candidates</h3>

          <h1>{leaderboard.length}</h1>

        </div>

        <div className="result-card">

          <h3>Average Score</h3>

          <h1>{statistics.average ?? "-"}</h1>

        </div>

        <div className="result-card">

          <h3>Top Candidate</h3>

          <h1>

            {leaderboard[0]?.candidate_id ?? "-"}

          </h1>

        </div>

      </div>

      <div className="results-container">

        <table className="results-table">

          <thead>

            <tr>

              <th>Rank</th>

              <th>Candidate</th>

              <th>Score</th>

            </tr>

          </thead>

          <tbody>

            {

              leaderboard.map((candidate, index) => (

                <tr key={index}>

                  <td>

                    <FaMedal

                      style={{

                        color:"#fbbf24",

                        marginRight:8

                      }}

                    />

                    #{index+1}

                  </td>

                  <td>

                    {candidate.candidate_id}

                  </td>

                  <td>

                    <span className="score-pill">

                      {candidate.score}

                    </span>

                  </td>

                </tr>

              ))

            }

          </tbody>

        </table>

      </div>

    </>

  );

}