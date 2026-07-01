"""
===========================================================
Configuration File
Project : Redrob AI Candidate Discovery
Team    : Team Nakshatra
===========================================================
"""

from pathlib import Path
import logging

# backend/
BASE_DIR = Path(__file__).resolve().parent

# backend/data/
DATA_DIR = BASE_DIR / "data"

# backend/output/
OUTPUT_DIR = BASE_DIR / "output"

# backend/models/
MODEL_DIR = BASE_DIR / "models"

# backend/services/
SERVICES_DIR = BASE_DIR / "services"

# backend/utils/
UTILS_DIR = BASE_DIR / "utils"

# Input Files

CANDIDATES_FILE = DATA_DIR / "candidates_100.jsonl"

SCHEMA_FILE = DATA_DIR / "candidate_schema.json"

JOB_DESCRIPTION_FILE = DATA_DIR / "job_description.docx"

SAMPLE_SUBMISSION_FILE = DATA_DIR / "sample_submission.csv"

# Output Files

OUTPUT_CSV = OUTPUT_DIR / "submission.csv"

LOG_FILE = OUTPUT_DIR / "backend.log"

# AI Model Configuration

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

DEVICE = "cpu"

BATCH_SIZE = 256

TOP_K = 100

# Ranking Weights

WEIGHTS = {

    "semantic_similarity": 0.45,

    "skills": 0.20,

    "experience": 0.15,

    "education": 0.05,

    "engagement": 0.10,

    "profile_quality": 0.05

}

# Feature Thresholds

MIN_PROFILE_COMPLETENESS = 0.60

MIN_SKILL_MATCH = 0.20

MIN_EXPERIENCE = 0

HONEYPOT_SCORE_THRESHOLD = 0.20

# Logging Configuration

LOG_LEVEL = logging.INFO

LOG_FORMAT = "%(asctime)s | %(levelname)s | %(message)s"

# Create Required Directories

OUTPUT_DIR.mkdir(parents=True,exist_ok=True)

MODEL_DIR.mkdir(exist_ok=True)

# Supported File Types

SUPPORTED_JOB_FORMATS = [

    ".docx",

    ".txt"

]

SUPPORTED_DATA_FORMATS = [

    ".jsonl"

]

# API Configuration

API_TITLE = "Redrob AI Candidate Discovery"

API_VERSION = "1.0.0"

API_DESCRIPTION = (
    "AI-powered intelligent candidate ranking system "
    "for the Hack2Skill Redrob Challenge."
)

# Miscellaneous

RANDOM_SEED = 42

EXPORT_ENCODING = "utf-8"

CSV_SEPARATOR = ","

MAX_REASONING_LENGTH = 250