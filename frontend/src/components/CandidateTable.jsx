import { useEffect, useState } from "react";
import { FaSearch, FaMedal } from "react-icons/fa";
import { getSummary } from "../services/rankingService";
import CandidateDetails from "./CandidateDetails";

export default function CandidateTable() {

    const [results, setResults] = useState([]);
    const [search, setSearch] = useState("");
    const [selectedCandidate, setSelectedCandidate] = useState(null);

    useEffect(() => {

        async function loadCandidates() {

            try {

                const data = await getSummary();

                setResults(data.results || []);

            } catch (err) {

                console.error(err);

            }

        }

        loadCandidates();

    }, []);

    const filtered = results.filter(candidate =>

        candidate.candidate_id
            .toLowerCase()
            .includes(search.toLowerCase())

    );

    return (
        <>
            <div className="candidate-table-section">
                <div className="table-header">
                    <h2>Candidate Rankings</h2>
                    <div className="search-box">
                        <FaSearch />
                        <input
                            placeholder="Search Candidate ID..."
                            value={search}
                            onChange={(e) => setSearch(e.target.value)}
                        />
                    </div>
                </div>
                <div className="candidate-table-container">
                    <table className="candidate-table">
                        <thead>
                            <tr>
                                <th>Rank</th>
                                <th>Candidate ID</th>
                                <th>Final Score</th>
                                <th>Recommendation</th>
                                <th>Reasoning</th>
                            </tr>
                        </thead>
                        <tbody>
                            {filtered.map((candidate) => (
                                <tr
                                    key={candidate.candidate_id}
                                    onClick={() => setSelectedCandidate(candidate)}
                                    style={{ cursor: "pointer" }}
                                >
                                    <td>
                                        <span className="rank-pill">
                                            <FaMedal />
                                            #{candidate.rank}
                                        </span>
                                    </td>
                                    <td>{candidate.candidate_id}</td>
                                    <td>
                                        <span className="score-pill">
                                            {candidate.final_score}
                                        </span>
                                    </td>
                                    <td>{candidate.recommendation}</td>
                                    <td>{candidate.reasoning}</td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            </div>
            {selectedCandidate && (
                <CandidateDetails
                    candidate={selectedCandidate}
                    onClose={() => setSelectedCandidate(null)}
                />
            )}
        </>
    );

}