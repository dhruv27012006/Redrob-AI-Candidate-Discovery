"""
===========================================================
Candidate Parser
Project : Redrob AI Candidate Discovery
===========================================================
"""

from typing import Dict, List

import logging

logger = logging.getLogger(__name__)


class CandidateParser:
    """
    Converts a raw candidate JSON object
    into a normalized candidate dictionary.
    """

    def __init__(self):
        pass

    # Safe Getter

    @staticmethod
    def safe_get(dictionary, key, default=None):

        if dictionary is None:
            return default

        return dictionary.get(key, default)
    
    # Profile

    def parse_profile(self, candidate: Dict):

        profile = candidate.get("profile", {})

        return {

            "candidate_id": candidate.get("candidate_id"),

            "name": profile.get("anonymized_name", ""),

            "headline": profile.get("headline", ""),

            "summary": profile.get("summary", ""),

            "location": profile.get("location", ""),

            "country": profile.get("country", ""),

            "years_of_experience":
                profile.get("years_of_experience", 0),

            "current_title":
                profile.get("current_title", ""),

            "current_company":
                profile.get("current_company", ""),

            "company_size":
                profile.get("current_company_size", ""),

            "industry":
                profile.get("current_industry", "")

        }

    # Skills

    def parse_skills(self, candidate: Dict):

        skills = candidate.get("skills", [])

        parsed = []

        for skill in skills:

            parsed.append({

                "name": skill.get("name", ""),

                "proficiency":
                    skill.get("proficiency", "beginner"),

                "endorsements":
                    skill.get("endorsements", 0),

                "duration":
                    skill.get("duration_months", 0)

            })

        return parsed

    # Career History

    def parse_career_history(self, candidate: Dict):

        history = candidate.get("career_history", [])

        parsed = []

        for job in history:

            parsed.append({

                "company": job.get("company", ""),

                "title": job.get("title", ""),

                "start_date": job.get("start_date"),

                "end_date": job.get("end_date"),

                "duration_months":
                    job.get("duration_months", 0),

                "is_current":
                    job.get("is_current", False),

                "industry":
                    job.get("industry", ""),

                "company_size":
                    job.get("company_size", ""),

                "description":
                    job.get("description", "")

            })

        return parsed

    # Education

    def parse_education(self, candidate: Dict):

        education = candidate.get("education", [])

        parsed = []

        for edu in education:

            parsed.append({

                "institution":
                    edu.get("institution", ""),

                "degree":
                    edu.get("degree", ""),

                "field":
                    edu.get("field_of_study", ""),

                "start_year":
                    edu.get("start_year"),

                "end_year":
                    edu.get("end_year"),

                "grade":
                    edu.get("grade"),

                "tier":
                    edu.get("tier", "unknown")

            })

        return parsed

    # Total Experience

    def total_experience_months(self, candidate: Dict):

        history = self.parse_career_history(candidate)

        months = 0

        for job in history:

            months += job["duration_months"]

        return months

    # Certifications

    def parse_certifications(self, candidate: Dict):

        certifications = candidate.get("certifications", [])

        parsed = []

        for cert in certifications:

            parsed.append({

                "name":
                    cert.get("name", ""),

                "issuer":
                    cert.get("issuer", ""),

                "year":
                    cert.get("year")

            })

        return parsed

    # Languages

    def parse_languages(self, candidate: Dict):

        languages = candidate.get("languages", [])

        parsed = []

        for language in languages:

            parsed.append({

                "language":
                    language.get("language", ""),

                "proficiency":
                    language.get(
                        "proficiency",
                        "basic"
                    )

            })

        return parsed
    
    # Redrob Signals

    def parse_redrob_signals(self, candidate: Dict):

        signals = candidate.get("redrob_signals", {})

        salary = signals.get(
            "expected_salary_range_inr_lpa",
            {}
        )

        return {

            "profile_completeness":
                signals.get(
                    "profile_completeness_score",
                    0
                ),

            "signup_date":
                signals.get("signup_date"),

            "last_active_date":
                signals.get("last_active_date"),

            "open_to_work":
                signals.get(
                    "open_to_work_flag",
                    False
                ),

            "profile_views":
                signals.get(
                    "profile_views_received_30d",
                    0
                ),

            "applications":
                signals.get(
                    "applications_submitted_30d",
                    0
                ),

            "recruiter_response_rate":
                signals.get(
                    "recruiter_response_rate",
                    0
                ),

            "avg_response_time":
                signals.get(
                    "avg_response_time_hours",
                    0
                ),

            "skill_assessments":
                signals.get(
                    "skill_assessment_scores",
                    {}
                ),

            "connections":
                signals.get(
                    "connection_count",
                    0
                ),

            "endorsements":
                signals.get(
                    "endorsements_received",
                    0
                ),

            "notice_period":
                signals.get(
                    "notice_period_days",
                    0
                ),

            "salary_min":
                salary.get("min", 0),

            "salary_max":
                salary.get("max", 0),

            "preferred_work_mode":
                signals.get(
                    "preferred_work_mode",
                    ""
                ),

            "relocation":
                signals.get(
                    "willing_to_relocate",
                    False
                ),

            "github_score":
                signals.get(
                    "github_activity_score",
                    -1
                ),

            "search_appearances":
                signals.get(
                    "search_appearance_30d",
                    0
                ),

            "saved_by_recruiters":
                signals.get(
                    "saved_by_recruiters_30d",
                    0
                ),

            "interview_completion":
                signals.get(
                    "interview_completion_rate",
                    0
                ),

            "offer_acceptance":
                signals.get(
                    "offer_acceptance_rate",
                    -1
                ),

            "verified_email":
                signals.get(
                    "verified_email",
                    False
                ),

            "verified_phone":
                signals.get(
                    "verified_phone",
                    False
                ),

            "linkedin":
                signals.get(
                    "linkedin_connected",
                    False
                )

        }

    # Profile Completeness

    def profile_quality(self, candidate: Dict):

        profile = self.parse_profile(candidate)

        score = 0

        if profile["headline"]:
            score += 1

        if profile["summary"]:
            score += 1

        if profile["current_company"]:
            score += 1

        if profile["current_title"]:
            score += 1

        if profile["industry"]:
            score += 1

        return score / 5

    # Parse Complete Candidate

    def parse_candidate(self, candidate: Dict):

        parsed = {

            "candidate_id":
                candidate.get("candidate_id"),

            "profile":
                self.parse_profile(candidate),

            "career_history":
                self.parse_career_history(candidate),

            "education":
                self.parse_education(candidate),

            "skills":
                self.parse_skills(candidate),

            "certifications":
                self.parse_certifications(candidate),

            "languages":
                self.parse_languages(candidate),

            "signals":
                self.parse_redrob_signals(candidate),

            "total_experience_months":
                self.total_experience_months(candidate),

            "profile_quality":
                self.profile_quality(candidate)

        }

        return parsed

    # Parse Multiple Candidates

    def parse_candidates(self, candidates: List[Dict]):

        parsed_candidates = []

        logger.info(
            f"Parsing {len(candidates)} candidates..."
        )

        for candidate in candidates:

            parsed_candidates.append(

                self.parse_candidate(candidate)

            )

        logger.info(
            "Candidate parsing completed."
        )

        return parsed_candidates

    # Candidate Summary

    def candidate_summary(self, parsed_candidate):

        profile = parsed_candidate["profile"]

        return {

            "candidate_id":
                parsed_candidate["candidate_id"],

            "name":
                profile["name"],

            "headline":
                profile["headline"],

            "experience":
                profile["years_of_experience"],

            "skills":

                len(

                    parsed_candidate["skills"]

                ),

            "certifications":

                len(

                    parsed_candidate["certifications"]

                ),

            "education":

                len(

                    parsed_candidate["education"]

                )

        }

    # Validate Candidate

    def validate_candidate(self, candidate):

        required = [

            "candidate_id",

            "profile",

            "skills",

            "education",

            "career_history",

            "signals"

        ]

        for field in required:

            if field not in candidate:

                logger.warning(

                    f"Missing field: {field}"

                )

                return False

        return True

# Test

if __name__ == "__main__":

    from services.data_loader import DataLoader

    loader = DataLoader()

    loader.validate_files()

    parser = CandidateParser()

    sample = loader.sample(1)[0]

    parsed = parser.parse_candidate(sample)

    print("\n")

    print("=" * 70)

    print("PARSED CANDIDATE")

    print("=" * 70)

    print()

    print(parsed)