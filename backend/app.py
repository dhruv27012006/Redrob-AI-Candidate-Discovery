"""
===========================================================
Redrob AI Candidate Discovery API
Team Nakshatra
===========================================================
"""

import logging
import traceback
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from config import (
    API_TITLE,
    API_VERSION,
    API_DESCRIPTION,
    LOG_FILE,
    LOG_FORMAT,
    LOG_LEVEL,
    TOP_K,
    OUTPUT_CSV,
)

from services.data_loader import DataLoader
from services.parser import CandidateParser
from services.feature_engineering import FeatureEngineer
from services.embedding import EmbeddingService
from services.ranker import CandidateRanker
from services.exporter import Exporter

# Logging

logging.basicConfig(

    level=LOG_LEVEL,

    format=LOG_FORMAT,

    handlers=[

        logging.FileHandler(LOG_FILE),

        logging.StreamHandler()

    ]

)

logger = logging.getLogger(__name__)

# FastAPI

app = FastAPI(

    title=API_TITLE,

    version=API_VERSION,

    description=API_DESCRIPTION

)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Services

loader = DataLoader()

parser = CandidateParser()

engineer = FeatureEngineer()

embedder = EmbeddingService()

ranker = CandidateRanker()

exporter = Exporter()

last_result = None

# Response Models

class RankResponse(BaseModel):

    success: bool

    total_candidates: int

    exported_file: str

    message: str

class SummaryResponse(BaseModel):

    statistics: dict

    leaderboard: list

    results: list

# Home

@app.get("/")
def home():

    return {

        "project": API_TITLE,

        "version": API_VERSION,

        "status": "Running",

        "team": "Team Nakshatra",

        "endpoints": [

            "/health",

            "/rank",

            "/summary",

            "/download/submission",

            "/download/report"

        ]

    }

# Health Check

@app.get("/health")
def health():

    try:

        loader.validate_files()

        return {

            "status": "Healthy",

            "model": embedder.summary(),

            "dataset": loader.dataset_info()

        }

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )

# Candidate Ranking

@app.post(
    "/rank",
    response_model=RankResponse
)
def rank_candidates(top_k: int = TOP_K):

    global last_result

    try:

        logger.info("=" * 70)
        logger.info("Starting Complete Ranking Pipeline")
        logger.info("=" * 70)

        loader.validate_files()

        raw_candidates = loader.load_candidates()

        parsed_candidates = parser.parse_candidates(
            raw_candidates
        )

        feature_vectors = engineer.generate_batch_features(
            parsed_candidates
        )

        job_description = loader.load_job_description()

        semantic_scores = embedder.batch_similarity(
            parsed_candidates,
            job_description
        )

        ranked_output = ranker.run(
            parsed_candidates,
            feature_vectors,
            semantic_scores,
            top_k=top_k
        )

        exporter.export_all(

            ranked_output["submission"],

            ranked_output["report"]

        )

        last_result = ranked_output

        logger.info("Pipeline Completed Successfully.")

        return RankResponse(

            success=True,

            total_candidates=len(parsed_candidates),

            exported_file=str(OUTPUT_CSV),

            message="Ranking completed successfully."

        )

    except Exception as e:

        logger.error(traceback.format_exc())

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )

# Summary

@app.get(
    "/summary",
    response_model=SummaryResponse
)
def summary():

    global last_result

    if last_result is None:

        raise HTTPException(

            status_code=404,

            detail="No ranking has been performed yet."

        )

    return SummaryResponse(

        statistics=last_result["report"]["statistics"],

        leaderboard=last_result["report"]["leaderboard"],

        results=last_result["report"]["results"]

    )

# Download Submission CSV

@app.get("/download/submission")
def download_submission():

    if not OUTPUT_CSV.exists():

        raise HTTPException(

            status_code=404,

            detail="Submission file not found."

        )

    return FileResponse(

        path=OUTPUT_CSV,

        filename="submission.csv",

        media_type="text/csv"

    )

# Download Debug Report

@app.get("/download/report")
def download_report():

    report_file = Path("output") / "debug_report.json"

    if not report_file.exists():

        raise HTTPException(

            status_code=404,

            detail="Debug report not found."

        )

    return FileResponse(

        path=report_file,

        filename="debug_report.json",

        media_type="application/json"

    )

# Generated Files

@app.get("/files")
def generated_files():

    return exporter.summary()

# Dataset Information

@app.get("/dataset")
def dataset_information():

    return loader.dataset_info()

# Startup Event

@app.on_event("startup")
async def startup_event():

    logger.info("=" * 70)
    logger.info("Redrob AI Candidate Discovery API Started")
    logger.info("=" * 70)

    try:

        loader.validate_files()

        logger.info("Required files validated successfully.")

        logger.info(embedder.summary())

    except Exception as e:

        logger.error(f"Startup validation failed: {e}")

# Shutdown Event

@app.on_event("shutdown")
async def shutdown_event():

    logger.info("=" * 70)
    logger.info("Application Shutdown")
    logger.info("=" * 70)

# API Information

@app.get("/info")
def api_info():

    return {

        "title": API_TITLE,

        "version": API_VERSION,

        "description": API_DESCRIPTION,

        "top_k": TOP_K,

        "output_file": str(OUTPUT_CSV),

        "model": embedder.summary(),

        "dataset": loader.dataset_info()

    }

# Run Server

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(

        "app:app",

        host="0.0.0.0",

        port=8000,

        reload=True

    )