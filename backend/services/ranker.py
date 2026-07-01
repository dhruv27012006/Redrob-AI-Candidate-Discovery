"""
===========================================================
Candidate Ranker
Project : Redrob AI Candidate Discovery
===========================================================
"""

import logging
from typing import Dict, List

from config import WEIGHTS

logger = logging.getLogger(__name__)


class CandidateRanker:

    def __init__(self):
        pass

    # Weighted Score

    def weighted_score(
            self,
            semantic_score: float,
            features: Dict
    ):

        score = (

            semantic_score *

            WEIGHTS["semantic_similarity"]

            +

            features["skill_score"] *

            WEIGHTS["skills"]

            +

            features["experience_score"] *

            WEIGHTS["experience"]

            +

            features["education_score"] *

            WEIGHTS["education"]

            +

            features["behavioral_score"] *

            WEIGHTS["engagement"]

            +

            features["profile_quality"] *

            WEIGHTS["profile_quality"]

        )

        return round(score, 4)

    # Recommendation

    def recommendation(
            self,
            score
    ):

        if score >= 0.90:
            return "Highly Recommended"

        if score >= 0.80:
            return "Recommended"

        if score >= 0.65:
            return "Consider"

        if score >= 0.50:
            return "Average"

        return "Low Priority"

    # Reasoning

    def reasoning(
            self,
            candidate,
            features,
            semantic_score
    ):

        reasons = []

        if semantic_score >= 0.80:
            reasons.append(
                "Strong semantic match"
            )

        if features["skill_score"] >= 0.75:
            reasons.append(
                "High technical skill score"
            )

        if features["experience_score"] >= 0.80:
            reasons.append(
                "Strong experience"
            )

        if features["behavioral_score"] >= 0.70:
            reasons.append(
                "Excellent platform engagement"
            )

        if features["github_score"] >= 0.70:
            reasons.append(
                "Active GitHub profile"
            )

        if not reasons:
            reasons.append(
                "Meets baseline job requirements"
            )

        return ", ".join(reasons)

    # Rank One Candidate

    def rank_candidate(
            self,
            candidate: Dict,
            features: Dict,
            semantic_score: float
    ):

        final_score = self.weighted_score(

            semantic_score,

            features

        )

        result = {

            "candidate_id":

                candidate["candidate_id"],

            "semantic_score":

                round(semantic_score, 4),

            "feature_scores":

                features,

            "final_score":

                final_score,

            "recommendation":

                self.recommendation(

                    final_score

                ),

            "reasoning":

                self.reasoning(

                    candidate,

                    features,

                    semantic_score

                )

        }

        return result

    # Rank Multiple Candidates

    def rank_candidates(
            self,
            candidates: List[Dict],
            feature_vectors: List[Dict],
            semantic_scores: List[float]
    ):

        logger.info(

            f"Ranking {len(candidates)} candidates..."

        )

        ranked = []

        for candidate, features, similarity in zip(

                candidates,

                feature_vectors,

                semantic_scores

        ):

            ranked.append(

                self.rank_candidate(

                    candidate,

                    features,

                    similarity

                )

            )

        logger.info(

            "Candidate ranking completed."

        )

        return ranked

    # Sort Candidates

    def sort_candidates(
            self,
            ranked: List[Dict]
    ):

        ranked.sort(

            key=lambda x:

            x["final_score"],

            reverse=True

        )

        return ranked

    # Assign Rank

    def assign_rank(
            self,
            ranked: List[Dict]
    ):

        for index, candidate in enumerate(

                ranked,

                start=1

        ):

            candidate["rank"] = index

        return ranked

    # Top K Candidates

    def top_k(
            self,
            ranked: List[Dict],
            k=100
    ):

        return ranked[:k]
    
    # Ranking Pipeline

    def ranking_pipeline(
            self,
            candidates,
            feature_vectors,
            semantic_scores,
            top_k=100
    ):

        ranked = self.rank_candidates(

            candidates,

            feature_vectors,

            semantic_scores

        )

        ranked = self.sort_candidates(

            ranked

        )

        ranked = self.assign_rank(

            ranked

        )

        ranked = self.top_k(

            ranked,

            top_k

        )

        logger.info(

            f"Top {len(ranked)} candidates selected."

        )

        return ranked

    # Remove Duplicate Candidates

    def remove_duplicates(
            self,
            ranked: List[Dict]
    ):

        seen = set()

        unique = []

        for candidate in ranked:

            cid = candidate["candidate_id"]

            if cid not in seen:

                seen.add(cid)

                unique.append(candidate)

        logger.info(

            f"Removed {len(ranked)-len(unique)} duplicate candidates."

        )

        return unique

    # Candidate Statistics

    def statistics(
            self,
            ranked: List[Dict]
    ):

        if len(ranked) == 0:

            return {}

        scores = [

            candidate["final_score"]

            for candidate in ranked

        ]

        return {

            "maximum":

                max(scores),

            "minimum":

                min(scores),

            "average":

                round(

                    sum(scores) / len(scores),

                    4

                ),

            "total_candidates":

                len(ranked)

        }

    # Leaderboard

    def leaderboard(
            self,
            ranked: List[Dict],
            top=10
    ):

        board = []

        for candidate in ranked[:top]:

            board.append({

                "rank":

                    candidate["rank"],

                "candidate_id":

                    candidate["candidate_id"],

                "score":

                    candidate["final_score"]

            })

        return board

    # Filter Invalid Candidates

    def filter_candidates(
            self,
            ranked: List[Dict],
            minimum_score=0.20
    ):

        filtered = []

        for candidate in ranked:

            if candidate["final_score"] >= minimum_score:

                filtered.append(candidate)

        logger.info(

            f"{len(filtered)} candidates remain after filtering."

        )

        return filtered

    # Normalize Scores

    def normalize_scores(
            self,
            ranked: List[Dict]
    ):

        if len(ranked) == 0:

            return ranked

        scores = [

            c["final_score"]

            for c in ranked

        ]

        minimum = min(scores)

        maximum = max(scores)

        if maximum == minimum:

            for candidate in ranked:

                candidate["normalized_score"] = 1.0

            return ranked

        for candidate in ranked:

            value = candidate["final_score"]

            candidate["normalized_score"] = round(

                (value - minimum) /

                (maximum - minimum),

                4

            )

        return ranked

    # Final Ranking Report

    def ranking_report(
            self,
            ranked: List[Dict]
    ):

        report = {

            "statistics":

                self.statistics(ranked),

            "leaderboard":

                self.leaderboard(ranked),

            "results":

                ranked

        }

        return report

    # Submission Format

    def submission_format(
            self,
            ranked: List[Dict]
    ):

        submission = []

        for candidate in ranked:

            submission.append({

                "candidate_id":
                    candidate["candidate_id"],

                "rank":
                    candidate["rank"],

                "score":
                    round(
                        candidate.get("normalized_score", candidate["final_score"]),
                        4
                    ),

                "reasoning":
                    candidate["reasoning"]

            })

        return submission

    # Complete Ranking Pipeline

    def run(
            self,
            candidates,
            feature_vectors,
            semantic_scores,
            top_k=100
    ):

        logger.info("=" * 60)
        logger.info("Starting Ranking Pipeline")
        logger.info("=" * 60)

        ranked = self.ranking_pipeline(

            candidates,

            feature_vectors,

            semantic_scores,

            top_k

        )

        ranked = self.remove_duplicates(

            ranked

        )

        ranked = self.filter_candidates(

            ranked

        )

        ranked = self.normalize_scores(

            ranked

        )

        report = self.ranking_report(

            ranked

        )

        submission = self.submission_format(

            ranked

        )

        logger.info("=" * 60)
        logger.info("Ranking Pipeline Completed")
        logger.info("=" * 60)

        return {

            "report": report,

            "submission": submission

        }

    # Best Candidate

    def best_candidate(
            self,
            ranked: List[Dict]
    ):

        if len(ranked) == 0:

            return None

        return ranked[0]

    # Search Candidate

    def search_candidate(
            self,
            ranked: List[Dict],
            candidate_id: str
    ):

        for candidate in ranked:

            if candidate["candidate_id"] == candidate_id:

                return candidate

        return None

# Test

if __name__ == "__main__":

    from services.data_loader import DataLoader
    from services.parser import CandidateParser
    from services.feature_engineering import FeatureEngineer
    from services.embedding import EmbeddingService

    loader = DataLoader()

    parser = CandidateParser()

    engineer = FeatureEngineer()

    embedder = EmbeddingService()

    ranker = CandidateRanker()

    loader.validate_files()

    raw_candidates = loader.sample(20)

    parsed_candidates = parser.parse_candidates(

        raw_candidates

    )

    feature_vectors = engineer.generate_batch_features(

        parsed_candidates

    )

    job = loader.load_job_description()

    similarities = embedder.batch_similarity(

        parsed_candidates,

        job

    )

    output = ranker.run(

        parsed_candidates,

        feature_vectors,

        similarities,

        top_k=10

    )

    print("\n")

    print("=" * 70)

    print("TOP 10 CANDIDATES")

    print("=" * 70)

    print()

    for candidate in output["submission"]:

        print(candidate)