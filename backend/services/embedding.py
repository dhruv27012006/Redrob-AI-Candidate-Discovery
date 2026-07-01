"""
===========================================================
Embedding Service
Project : Redrob AI Candidate Discovery
===========================================================
"""

import logging
from typing import Dict, List

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from config import MODEL_NAME, DEVICE

logger = logging.getLogger(__name__)


class EmbeddingService:
    """
    Handles all embedding operations.
    """

    def __init__(self):

        logger.info("Loading SentenceTransformer model...")

        self.model = SentenceTransformer(

            MODEL_NAME,

            device=DEVICE

        )

        logger.info("Model Loaded Successfully.")

        self.embedding_cache = {}

    # Build Candidate Text

    def build_candidate_text(
            self,
            candidate: Dict
    ):

        profile = candidate["profile"]

        skills = [

            skill.get("name","")

            for skill in candidate.get("skills",[])

        ]

        education = [

            edu.get("degree","")

            for edu in candidate.get("education",[])

        ]

        certifications = [

            cert.get("name","")

            for cert in candidate.get("certifications",[])

        ]

        experience = []

        for job in candidate["career_history"]:

            experience.append(

                job.get("title","")

            )

            experience.append(

                job.get("description","")

            )

        text = " ".join([

            profile.get("headline",""),

            profile.get("summary",""),

            " ".join(skills),

            " ".join(education),

            " ".join(certifications),

            " ".join(experience)

        ])

        return text.strip()

    # Build Job Description Text

    def build_job_text(

            self,

            job_description: str

    ):

        return job_description.strip()

    # Single Embedding

    def encode(

            self,

            text: str

    ):

        return self.model.encode(

            text,

            convert_to_numpy=True,

            normalize_embeddings=True

        )

    # Batch Embeddings

    def batch_encode(

            self,

            texts: List[str],

            batch_size=64

    ):

        return self.model.encode(

            texts,

            batch_size=batch_size,

            convert_to_numpy=True,

            normalize_embeddings=True,

            show_progress_bar=True

        )

    # Candidate Embedding

    def candidate_embedding(
            self,
            candidate: Dict
    ):

        candidate_id = candidate["candidate_id"]

        if candidate_id in self.embedding_cache:

            return self.embedding_cache[candidate_id]

        text = self.build_candidate_text(candidate)

        embedding = self.encode(text)

        self.embedding_cache[candidate_id] = embedding

        return embedding

    # Job Description Embedding

    def job_embedding(
            self,
            job_description: str
    ):

        return self.encode(

            self.build_job_text(job_description)

        )

    # Batch Candidate Embeddings

    def batch_candidate_embeddings(
            self,
            candidates: List[Dict]
    ):

        texts = []

        candidate_ids = []

        for candidate in candidates:

            candidate_ids.append(

                candidate["candidate_id"]

            )

            texts.append(

                self.build_candidate_text(candidate)

            )

        embeddings = self.batch_encode(texts)

        for cid, embedding in zip(

                candidate_ids,

                embeddings

        ):

            self.embedding_cache[cid] = embedding

        return embeddings

    # Cosine Similarity

    def similarity(
            self,
            embedding1,
            embedding2
    ):

        score = cosine_similarity(

            embedding1.reshape(1, -1),

            embedding2.reshape(1, -1)

        )[0][0]

        return float(score)

    # Candidate Similarity

    def candidate_similarity(
            self,
            candidate: Dict,
            job_description: str
    ):

        candidate_embedding = self.candidate_embedding(

            candidate

        )

        job_embedding = self.job_embedding(

            job_description

        )

        return self.similarity(

            candidate_embedding,

            job_embedding

        )

    # Batch Similarity

    def batch_similarity(
            self,
            candidates: List[Dict],
            job_description: str
    ):

        logger.info(

            "Calculating semantic similarity..."

        )

        job_embedding = self.job_embedding(

            job_description

        )

        candidate_embeddings = self.batch_candidate_embeddings(

            candidates

        )

        scores = []

        for embedding in candidate_embeddings:

            score = self.similarity(

                embedding,

                job_embedding

            )

            scores.append(score)

        return scores

    # Clear Embedding Cache

    def clear_cache(self):

        self.embedding_cache.clear()

        logger.info("Embedding cache cleared.")

    # Cache Information

    def cache_info(self):

        return {

            "cached_candidates":

                len(self.embedding_cache)

        }

    # Top K Semantic Matches

    def top_k_matches(
            self,
            candidates: List[Dict],
            job_description: str,
            k=100
    ):

        similarities = self.batch_similarity(

            candidates,

            job_description

        )

        ranked = []

        for candidate, score in zip(

                candidates,

                similarities

        ):

            ranked.append({

                "candidate_id":

                    candidate["candidate_id"],

                "candidate":

                    candidate,

                "semantic_similarity":

                    float(score)

            })

        ranked.sort(

            key=lambda x:

            x["semantic_similarity"],

            reverse=True

        )

        return ranked[:k]

    # Similarity Statistics

    def similarity_statistics(

            self,

            similarities: List[float]

    ):

        if len(similarities) == 0:

            return {}

        similarities = np.array(similarities)

        return {

            "maximum":

                float(np.max(similarities)),

            "minimum":

                float(np.min(similarities)),

            "average":

                float(np.mean(similarities)),

            "median":

                float(np.median(similarities))

        }

    # Normalize Similarity

    def normalize_similarity(

            self,

            similarity: float

    ):

        similarity = max(

            0.0,

            min(

                1.0,

                similarity

            )

        )

        return round(

            similarity,

            4

        )

    # Normalize Batch

    def normalize_batch(

            self,

            similarities: List[float]

    ):

        return [

            self.normalize_similarity(score)

            for score in similarities

        ]

    # Semantic Search

    def semantic_search(

            self,

            candidates: List[Dict],

            job_description: str,

            top_k=100

    ):

        logger.info(

            "Running semantic search..."

        )

        ranked = self.top_k_matches(

            candidates,

            job_description,

            top_k

        )

        logger.info(

            f"Retrieved Top {top_k} candidates."

        )

        return ranked

    # Performance Summary

    def summary(self):

        return {

            "model":

                MODEL_NAME,

            "device":

                DEVICE,

            "cached_embeddings":

                len(self.embedding_cache)

        }

    # Complete Embedding Pipeline

    def embedding_pipeline(
            self,
            candidates: List[Dict],
            job_description: str,
            top_k: int = 100
    ):

        logger.info("=" * 60)
        logger.info("Starting Embedding Pipeline")
        logger.info("=" * 60)

        ranked = self.semantic_search(
            candidates,
            job_description,
            top_k
        )

        similarities = [

            candidate["semantic_similarity"]

            for candidate in ranked

        ]

        stats = self.similarity_statistics(
            similarities
        )

        logger.info(
            f"Retrieved Top {len(ranked)} Candidates"
        )

        logger.info(
            f"Average Similarity : {stats['average']:.4f}"
        )

        logger.info(
            "=" * 60
        )

        return {

            "results": ranked,

            "statistics": stats

        }

    # Process Dataset in Batches

    def process_batches(
            self,
            candidates: List[Dict],
            job_description: str,
            batch_size=500
    ):

        all_results = []

        total = len(candidates)

        logger.info(
            f"Processing {total} candidates..."
        )

        for start in range(0, total, batch_size):

            end = min(
                start + batch_size,
                total
            )

            batch = candidates[start:end]

            results = self.top_k_matches(
                batch,
                job_description,
                len(batch)
            )

            all_results.extend(results)

            logger.info(
                f"Processed {end}/{total}"
            )

        all_results.sort(
            key=lambda x: x["semantic_similarity"],
            reverse=True
        )

        return all_results

    # Export Cache

    def export_cache(self):

        return self.embedding_cache

    # Import Cache

    def import_cache(
            self,
            cache
    ):

        self.embedding_cache = cache

        logger.info(
            f"Imported {len(cache)} cached embeddings."
        )

# Test

if __name__ == "__main__":

    from services.data_loader import DataLoader
    from services.parser import CandidateParser

    loader = DataLoader()

    parser = CandidateParser()

    embedder = EmbeddingService()

    loader.validate_files()

    raw_candidates = loader.sample(5)

    candidates = parser.parse_candidates(
        raw_candidates
    )

    job = loader.load_job_description()

    output = embedder.embedding_pipeline(
        candidates,
        job,
        top_k=5
    )

    print("\n")

    print("=" * 70)

    print("TOP SEMANTIC MATCHES")

    print("=" * 70)

    for candidate in output["results"]:

        print(

            candidate["candidate_id"],

            round(

                candidate["semantic_similarity"],

                4

            )

        )

    print("\nStatistics")

    print(output["statistics"])