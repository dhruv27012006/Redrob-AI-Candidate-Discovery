"""
===========================================================
Data Loader
Project : Redrob AI Candidate Discovery
===========================================================
"""

from pathlib import Path
import orjson
import logging
from typing import Dict, List, Generator

from config import (
    CANDIDATES_FILE,
    SCHEMA_FILE,
    JOB_DESCRIPTION_FILE,
)

from docx import Document

logger = logging.getLogger(__name__)


class DataLoader:
    """
    Loads candidate dataset, schema,
    and job description.
    """

    def __init__(self):

        self.candidates_file = CANDIDATES_FILE
        self.schema_file = SCHEMA_FILE
        self.job_file = JOB_DESCRIPTION_FILE

    # Validate Files

    def validate_files(self):

        if not self.candidates_file.exists():
            raise FileNotFoundError(
                f"Candidates file not found:\n{self.candidates_file}"
            )

        if not self.schema_file.exists():
            raise FileNotFoundError(
                f"Schema file not found:\n{self.schema_file}"
            )

        if not self.job_file.exists():
            raise FileNotFoundError(
                f"Job Description not found:\n{self.job_file}"
            )

        logger.info("All required files found.")

    # Load Candidate Schema

    def load_schema(self) -> Dict:

        logger.info("Loading candidate schema...")

        with open(self.schema_file, "rb") as f:

            schema = orjson.loads(f.read())

        logger.info("Schema Loaded Successfully.")

        return schema

    # Load Job Description

    def load_job_description(self) -> str:

        logger.info("Loading Job Description...")

        doc = Document(self.job_file)

        paragraphs = []

        for para in doc.paragraphs:

            text = para.text.strip()

            if text:

                paragraphs.append(text)

        logger.info("Job Description Loaded.")

        return "\n".join(paragraphs)

    # Candidate Generator

    def candidate_generator(self) -> Generator[Dict, None, None]:

        logger.info("Reading Candidates...")

        with open(self.candidates_file, "rb") as file:

            for line in file:

                line = line.strip()

                if not line:

                    continue

                try:

                    candidate = orjson.loads(line)

                    yield candidate

                except Exception as e:

                    logger.warning(f"Invalid Candidate Skipped : {e}")

    # Load All Candidates

    def load_candidates(self) -> List[Dict]:

        candidates = []

        for candidate in self.candidate_generator():

            candidates.append(candidate)

        logger.info(
            f"{len(candidates)} candidates loaded successfully."
        )

        return candidates

    # Batch Loader

    def batch_loader(self, batch_size=500):

        batch = []

        for candidate in self.candidate_generator():

            batch.append(candidate)

            if len(batch) == batch_size:

                yield batch

                batch = []

        if batch:

            yield batch
    
    # Dataset Information

    def dataset_info(self):

        total = 0

        for _ in self.candidate_generator():

            total += 1

        info = {

            "total_candidates": total,

            "schema_file": str(self.schema_file),

            "job_description": str(self.job_file),

        }

        return info

    # Sample Candidates

    def sample(self, n=5):

        samples = []

        for i, candidate in enumerate(self.candidate_generator()):

            samples.append(candidate)

            if i + 1 >= n:

                break

        return samples

# Test

if __name__ == "__main__":

    loader = DataLoader()

    loader.validate_files()

    print("\nDataset Information\n")

    print(loader.dataset_info())

    print("\nLoading Job Description...\n")

    job = loader.load_job_description()

    print(job[:500])

    print("\nSample Candidate\n")

    sample = loader.sample(1)

    print(sample)