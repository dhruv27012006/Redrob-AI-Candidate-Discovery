"""
===========================================================
Feature Engineering
Redrob Candidate Ranking System
===========================================================
"""

from typing import Dict, List
import logging

logger = logging.getLogger(__name__)


class FeatureEngineer:

    def __init__(self):
        pass

    # Experience Score

    def experience_score(self, candidate: Dict):

        years = candidate["profile"].get(
            "years_of_experience",
            0
        )

        if years >= 10:
            return 1.0

        if years >= 7:
            return 0.9

        if years >= 5:
            return 0.8

        if years >= 3:
            return 0.6

        if years >= 1:
            return 0.4

        return 0.2

    # Skill Score

    def skill_score(self, candidate: Dict):

        skills = candidate["skills"]

        if len(skills) == 0:
            return 0

        score = 0

        for skill in skills:

            proficiency = skill["proficiency"].lower()

            if proficiency == "expert":
                score += 5

            elif proficiency == "advanced":
                score += 4

            elif proficiency == "intermediate":
                score += 3

            elif proficiency == "beginner":
                score += 1

            score += min(
                skill["endorsements"],
                20
            ) * 0.05

        return score / len(skills)

    # Education Score

    def education_score(self, candidate: Dict):

        education = candidate["education"]

        if len(education) == 0:
            return 0

        highest = education[0]

        tier = highest.get(
            "tier",
            "unknown"
        ).lower()

        mapping = {

            "tier_1": 1.0,

            "tier_2": 0.8,

            "tier_3": 0.6,

            "unknown": 0.5

        }

        return mapping.get(
            tier,
            0.5
        )

    # Career Stability Score

    def career_stability_score(self, candidate: Dict):

        jobs = candidate["career_history"]

        if len(jobs) == 0:
            return 0

        total_months = 0

        for job in jobs:
            total_months += job.get(
                "duration_months",
                0
            )

        average = total_months / len(jobs)

        if average >= 36:
            return 1.0

        if average >= 24:
            return 0.8

        if average >= 12:
            return 0.6

        if average >= 6:
            return 0.4

        return 0.2

    # Certification Score

    def certification_score(self, candidate: Dict):

        certifications = candidate["certifications"]

        count = len(certifications)

        if count >= 10:
            return 1.0

        if count >= 6:
            return 0.8

        if count >= 3:
            return 0.6

        if count >= 1:
            return 0.4

        return 0

    # Language Score

    def language_score(self, candidate: Dict):

        languages = candidate["languages"]

        if len(languages) == 0:
            return 0

        score = 0

        for language in languages:

            level = language["proficiency"].lower()

            if level == "native":
                score += 1

            elif level == "fluent":
                score += 0.9

            elif level == "professional":
                score += 0.8

            elif level == "intermediate":
                score += 0.6

            else:
                score += 0.3

        return score / len(languages)

    # Profile Quality

    def profile_quality_score(self, candidate: Dict):

        return candidate.get(
            "profile_quality",
            0
        )

    # Recruiter Engagement

    def recruiter_engagement_score(self, candidate: Dict):

        signals = candidate["signals"]

        views = signals.get(
            "profile_views",
            0
        )

        saves = signals.get(
            "saved_by_recruiters",
            0
        )

        response = signals.get(
            "recruiter_response_rate",
            0
        )

        score = (

            min(views, 100) * 0.30 +

            min(saves, 50) * 0.40 +

            response * 30

        )

        return score / 100

    # Activity Score

    def activity_score(self, candidate: Dict):

        signals = candidate["signals"]

        activity = 0

        activity += min(

            signals.get(
                "applications",
                0
            ),

            30

        )

        activity += min(

            signals.get(
                "search_appearances",
                0
            ),

            50

        ) * 0.5

        activity += min(

            signals.get(
                "connections",
                0
            ),

            500

        ) * 0.02

        return activity / 100

    # GitHub Score

    def github_score(self, candidate: Dict):

        github = candidate["signals"].get(
            "github_score",
            -1
        )

        if github == -1:
            return 0.5

        return github / 100
    
    # Interview Score

    def interview_score(self, candidate: Dict):

        rate = candidate["signals"].get(
            "interview_completion",
            0
        )

        return rate

    # Offer Acceptance

    def offer_score(self, candidate: Dict):

        score = candidate["signals"].get(
            "offer_acceptance",
            -1
        )

        if score == -1:
            return 0.5

        return score

    # Notice Period

    def notice_period_score(self, candidate: Dict):

        notice = candidate["signals"].get(
            "notice_period",
            90
        )

        if notice <= 15:
            return 1.0

        if notice <= 30:
            return 0.9

        if notice <= 60:
            return 0.7

        if notice <= 90:
            return 0.5

        return 0.3

    # Salary Expectation

    def salary_score(
        self,
        candidate: Dict,
        target_salary=15
    ):

        minimum = candidate["signals"].get(
            "salary_min",
            target_salary
        )

        if minimum <= target_salary:
            return 1.0

        difference = minimum - target_salary

        penalty = difference / target_salary

        return max(0.2, 1 - penalty)

    # Work Preference

    def work_mode_score(self, candidate: Dict):

        mode = candidate["signals"].get(
            "preferred_work_mode",
            ""
        ).lower()

        if mode == "remote":
            return 1.0

        if mode == "hybrid":
            return 0.9

        if mode == "onsite":
            return 0.8

        return 0.6

    # Relocation Score

    def relocation_score(self, candidate: Dict):

        return float(

            candidate["signals"].get(

                "relocation",

                False

            )

        )

    # Verification Score

    def verification_score(self, candidate: Dict):

        signals = candidate["signals"]

        score = 0

        if signals.get("verified_email", False):
            score += 0.5

        if signals.get("verified_phone", False):
            score += 0.3

        if signals.get("linkedin", False):
            score += 0.2

        return score

    # Behavioral Score

    def behavioral_score(self, candidate: Dict):

        score = 0

        score += self.activity_score(candidate) * 0.25

        score += self.recruiter_engagement_score(candidate) * 0.30

        score += self.github_score(candidate) * 0.15

        score += self.interview_score(candidate) * 0.15

        score += self.offer_score(candidate) * 0.15

        return score

    # Generate Feature Vector

    def generate_features(self, candidate: Dict):

        features = {

            "candidate_id":
                candidate["candidate_id"],

            "experience_score":
                self.experience_score(candidate),

            "skill_score":
                self.skill_score(candidate),

            "education_score":
                self.education_score(candidate),

            "career_stability":
                self.career_stability_score(candidate),

            "certification_score":
                self.certification_score(candidate),

            "language_score":
                self.language_score(candidate),

            "profile_quality":
                self.profile_quality_score(candidate),

            "recruiter_score":
                self.recruiter_engagement_score(candidate),

            "activity_score":
                self.activity_score(candidate),

            "github_score":
                self.github_score(candidate),

            "interview_score":
                self.interview_score(candidate),

            "offer_score":
                self.offer_score(candidate),

            "notice_period_score":
                self.notice_period_score(candidate),

            "salary_score":
                self.salary_score(candidate),

            "work_mode_score":
                self.work_mode_score(candidate),

            "relocation_score":
                self.relocation_score(candidate),

            "verification_score":
                self.verification_score(candidate),

            "behavioral_score":
                self.behavioral_score(candidate)

        }

        return features

    # Generate Batch Features

    def generate_batch_features(
            self,
            candidates: List[Dict]
    ):

        logger.info(
            f"Generating features for {len(candidates)} candidates..."
        )

        feature_list = []

        for candidate in candidates:

            feature_list.append(

                self.generate_features(candidate)

            )

        logger.info("Feature generation completed.")

        return feature_list

    # Normalize Features

    def normalize_features(
            self,
            features: Dict
    ):

        normalized = {}

        for key, value in features.items():

            if key == "candidate_id":
                normalized[key] = value
                continue

            try:

                value = float(value)

                value = max(0.0, min(1.0, value))

                normalized[key] = round(value, 4)

            except Exception:

                normalized[key] = value

        return normalized

# Test Feature Engineering

if __name__ == "__main__":

    from services.data_loader import DataLoader
    from services.parser import CandidateParser

    loader = DataLoader()

    parser = CandidateParser()

    engineer = FeatureEngineer()

    loader.validate_files()

    candidate = loader.sample(1)[0]

    parsed = parser.parse_candidate(candidate)

    features = engineer.generate_features(parsed)

    normalized = engineer.normalize_features(features)

    print("\n")

    print("=" * 70)

    print("FEATURE VECTOR")

    print("=" * 70)

    for key, value in normalized.items():

        print(f"{key:25} : {value}")