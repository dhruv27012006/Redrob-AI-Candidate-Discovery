"""
===========================================================
Exporter Service
Project : Redrob AI Candidate Discovery
===========================================================
"""

import json
import logging
from pathlib import Path
from typing import List, Dict

import pandas as pd

from config import (
    OUTPUT_DIR,
    OUTPUT_CSV
)

logger = logging.getLogger(__name__)


class Exporter:

    def __init__(self):

        OUTPUT_DIR.mkdir(

            exist_ok=True,

            parents=True

        )

    # Validate Submission

    def validate_submission(
            self,
            submission: List[Dict]
    ):

        required = [

            "candidate_id",

            "rank",

            "score",

            "reasoning"

        ]

        if len(submission) == 0:

            raise ValueError(

                "Submission is empty."

            )

        for row in submission:

            for field in required:

                if field not in row:

                    raise ValueError(

                        f"Missing field: {field}"

                    )

        logger.info(

            "Submission validated successfully."

        )

        return True

    # DataFrame

    def dataframe(
            self,
            submission: List[Dict]
    ):

        self.validate_submission(

            submission

        )

        df = pd.DataFrame(

            submission

        )

        return df

    # CSV Export

    def export_csv(
            self,
            submission: List[Dict],
            filename=None
    ):

        if filename is None:

            filename = OUTPUT_CSV

        df = self.dataframe(

            submission

        )

        df.to_csv(

            filename,

            index=False

        )

        logger.info(

            f"CSV exported to {filename}"

        )

        return Path(filename)

    # JSON Export

    def export_json(
            self,
            submission: List[Dict],
            filename=None
    ):

        if filename is None:

            filename = OUTPUT_DIR / "submission.json"

        self.validate_submission(
            submission
        )

        with open(
                filename,
                "w",
                encoding="utf-8"
        ) as file:

            json.dump(
                submission,
                file,
                indent=4,
                ensure_ascii=False
            )

        logger.info(
            f"JSON exported to {filename}"
        )

        return Path(filename)

    # Excel Export

    def export_excel(
            self,
            submission: List[Dict],
            filename=None
    ):

        if filename is None:

            filename = OUTPUT_DIR / "submission.xlsx"

        df = self.dataframe(
            submission
        )

        df.to_excel(
            filename,
            index=False
        )

        logger.info(
            f"Excel exported to {filename}"
        )

        return Path(filename)

    # File Information

    def file_info(
            self,
            filepath
    ):

        filepath = Path(filepath)

        if not filepath.exists():

            return None

        return {

            "name":
                filepath.name,

            "size_kb":
                round(
                    filepath.stat().st_size / 1024,
                    2
                ),

            "absolute_path":
                str(filepath.resolve())

        }

    # Export Statistics

    def export_statistics(
            self,
            submission
    ):

        return {

            "total_candidates":

                len(submission),

            "highest_rank":

                1 if submission else 0,

            "lowest_rank":

                len(submission)

        }

    # Automatic Filename

    def generate_filename(
            self,
            prefix="submission",
            extension="csv"
    ):

        from datetime import datetime

        timestamp = datetime.now().strftime(

            "%Y%m%d_%H%M%S"

        )

        filename = f"{prefix}_{timestamp}.{extension}"

        return OUTPUT_DIR / filename

    # Submission Preview

    def preview(
            self,
            submission: List[Dict],
            n: int = 10
    ):

        self.validate_submission(submission)

        return submission[:n]

    # Export Top Candidates

    def export_top_candidates(
            self,
            submission: List[Dict],
            top_k: int = 100,
            filename=None
    ):

        if filename is None:

            filename = OUTPUT_DIR / f"top_{top_k}_candidates.csv"

        top_candidates = submission[:top_k]

        df = pd.DataFrame(top_candidates)

        df.to_csv(

            filename,

            index=False

        )

        logger.info(

            f"Top {top_k} candidates exported."

        )

        return Path(filename)

    # Leaderboard

    def export_leaderboard(
            self,
            submission: List[Dict],
            top_k: int = 20,
            filename=None
    ):

        if filename is None:

            filename = OUTPUT_DIR / "leaderboard.csv"

        leaderboard = []

        for candidate in submission[:top_k]:

            leaderboard.append({

                "Rank":

                    candidate["rank"],

                "Candidate ID":

                    candidate["candidate_id"],

                "Score":

                    candidate["score"]

            })

        pd.DataFrame(

            leaderboard

        ).to_csv(

            filename,

            index=False

        )

        logger.info(

            "Leaderboard exported."

        )

        return Path(filename)

    # Debug Report

    def export_debug_report(
            self,
            report: Dict,
            filename=None
    ):

        if filename is None:

            filename = OUTPUT_DIR / "debug_report.json"

        with open(

                filename,

                "w",

                encoding="utf-8"

        ) as file:

            json.dump(

                report,

                file,

                indent=4,

                ensure_ascii=False

            )

        logger.info(

            "Debug report exported."

        )

        return Path(filename)

    # Export Summary

    def export_summary(
            self,
            submission: List[Dict]
    ):

        stats = self.export_statistics(

            submission

        )

        return {

            "total_candidates":

                stats["total_candidates"],

            "highest_rank":

                stats["highest_rank"],

            "lowest_rank":

                stats["lowest_rank"],

            "preview":

                self.preview(

                    submission,

                    5

                )

        }
    
    # Output Files

    def generated_files(self):

        files = []

        for file in OUTPUT_DIR.iterdir():

            if file.is_file():

                files.append({

                    "name":

                        file.name,

                    "size_kb":

                        round(

                            file.stat().st_size / 1024,

                            2

                        )

                })

        return files
    
    # Complete Export Pipeline

    def export_all(
            self,
            submission: List[Dict],
            report: Dict = None
    ):

        logger.info("=" * 60)
        logger.info("Starting Export Pipeline")
        logger.info("=" * 60)

        csv_file = self.export_csv(submission)

        json_file = self.export_json(submission)

        excel_file = self.export_excel(submission)

        leaderboard_file = self.export_leaderboard(submission)

        top100_file = self.export_top_candidates(
            submission,
            top_k=100
        )

        debug_file = None

        if report is not None:

            debug_file = self.export_debug_report(report)

        logger.info("=" * 60)
        logger.info("Export Pipeline Completed")
        logger.info("=" * 60)

        return {

            "csv": str(csv_file),

            "json": str(json_file),

            "excel": str(excel_file),

            "leaderboard": str(leaderboard_file),

            "top100": str(top100_file),

            "debug": str(debug_file) if debug_file else None

        }

    # Output Summary

    def summary(self):

        return {

            "output_directory":

                str(OUTPUT_DIR),

            "generated_files":

                self.generated_files()

        }

# Test

if __name__ == "__main__":

    exporter = Exporter()

    submission = [

        {

            "candidate_id": "CAND001",

            "rank": 1,

            "score": 0.9825,

            "reasoning":
                "Strong semantic match, excellent technical skills."

        },

        {

            "candidate_id": "CAND002",

            "rank": 2,

            "score": 0.9512,

            "reasoning":
                "High recruiter engagement and solid experience."

        }

    ]

    report = {

        "statistics": {

            "total_candidates": 2,

            "maximum": 0.9825,

            "minimum": 0.9512,

            "average": 0.9668

        }

    }

    output = exporter.export_all(

        submission,

        report

    )

    print("\n")

    print("=" * 70)

    print("GENERATED FILES")

    print("=" * 70)

    for key, value in output.items():

        print(f"{key:15} : {value}")

    print("\n")

    print(exporter.summary())