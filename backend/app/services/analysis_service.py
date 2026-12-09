import re
from typing import Any, Dict, List, Optional

from app.services.ml_engine import (
    compute_calibrated_ats_score,
    extract_sections_structured,
    extract_skills_robust,
    match_resume_to_job_description,
)


def parse_resume_text(text: str) -> dict:
    """Parse resume text into structured fields using boundary-enforced taxonomy & section slicing."""
    return extract_sections_structured(text)


def match_resume_to_jd(
    resume_skills: list[str],
    jd_text: str,
    resume_text: Optional[str] = None
) -> dict:
    """
    Match resume against job description using Dual-Stage Hybrid Engine:
    - Lexical boundary-enforced matching
    - Semantic VSM / Dense bi-encoder similarity
    """
    # If full resume text wasn't passed directly, synthesize from known skills
    text_repr = resume_text if resume_text else " ".join(resume_skills)
    match_result = match_resume_to_job_description(
        resume_text=text_repr,
        jd_text=jd_text,
        resume_skills=resume_skills
    )
    return match_result


def compute_ats_score(
    skill_match_pct: float,
    quality_notes: list[str],
    semantic_match_pct: Optional[float] = None,
    word_count: int = 250
) -> dict:
    """Compute statistically calibrated ATS compatibility score."""
    effective_semantic = semantic_match_pct if semantic_match_pct is not None else skill_match_pct
    return compute_calibrated_ats_score(
        lexical_pct=skill_match_pct,
        semantic_pct=effective_semantic,
        quality_notes=quality_notes,
        word_count=word_count
    )


def build_suggestions(missing_skills: list[str], quality_notes: list[str]) -> list[str]:
    """Generate high-priority actionable recommendations for candidate improvement."""
    suggestions = []
    if missing_skills:
        core_missing = missing_skills[:5]
        suggestions.append(
            f"High-Priority Competency Gaps: Incorporate demonstrable project evidence for [{', '.join(core_missing)}]."
        )
    for note in quality_notes[:3]:
        suggestions.append(f"Format & Structure Optimization: {note}")
    suggestions.append(
        "STAR Methodology: Frame achievements as [Situation -> Task -> Action -> Measurable Technical Result]."
    )
    # Deduplicate while preserving order
    seen = set()
    deduped = []
    for s in suggestions:
        if s not in seen:
            seen.add(s)
            deduped.append(s)
    return deduped


def generate_mock_questions(
    resume_skills: list[str],
    jd_text: str,
    per_category: int,
    missing_skills: Optional[list[str]] = None
) -> dict:
    """Generate categorized technical, architectural, and behavioral mock interview questions aligned with resume and JD gaps."""
    present = resume_skills or ["Python", "SQL", "Git"]
    missing = missing_skills or []

    # Dynamic fallback technical questions targeting BOTH candidate strengths and detected gaps
    technical = []
    if missing:
        technical.append(
            f"The job requirements highlight {missing[0]}, which appears as a competency gap. How would you apply your experience in {present[0]} to rapidly ramp up in {missing[0]}?"
        )
    if len(missing) > 1 and len(present) > 1:
        technical.append(
            f"How would you integrate {present[1]} with {missing[1]} in an enterprise architecture, and what potential failure modes would you mitigate?"
        )
    for skill in present:
        if len(technical) >= per_category:
            break
        technical.append(
            f"Explain how you utilized {skill} in production or an academic project, including key architectural trade-offs."
        )

    project = [
        f"Walk me through the system architecture of your most technically complex project involving {present[0] if present else 'distributed backend systems'}.",
        f"Describe a critical failure, bottleneck, or bug you encountered in implementation and how you resolved it.",
        f"How did you validate model or application performance, and what metrics governed your optimization?",
    ][:per_category]

    hr = [
        f"Give a 60-second summary highlighting your core technical competencies for this specific role.",
        f"How do you approach learning and integrating an unfamiliar technology stack within tight project deadlines?",
        f"Discuss a time in an Agile team where you had to justify a technical architectural decision to peers or supervisors.",
    ][:per_category]

    return {
        "technical": technical[:per_category],
        "project_based": project[:per_category],
        "hr": hr[:per_category],
        "jd_context": jd_text[:220] if jd_text else "",
    }


def evaluate_answer(question: str, answer: str) -> dict:
    """Evaluate interview answer using length, semantic token relevance, and structural completeness."""
    answer_words = re.findall(r"\w+", answer.lower())
    question_words = {w for w in re.findall(r"\w+", question.lower()) if len(w) > 3}
    overlap = len(question_words.intersection(answer_words))

    # Algorithmic scoring with differentiated scoring bands
    base = 2.5
    length_bonus = min(len(answer_words) / 30.0, 4.0)
    relevance_bonus = min(overlap * 0.7, 3.5)
    score = round(min(base + length_bonus + relevance_bonus, 10.0), 1)

    strengths = []
    if len(answer_words) >= 40:
        strengths.append("Demonstrated substantial depth and technical vocabulary.")
    if overlap >= 2:
        strengths.append("Directly addressed key concepts referenced in the interview question.")
    if not strengths:
        strengths.append("Provided a baseline response; needs expansion with technical specifics.")

    missing = []
    if len(answer_words) < 30:
        missing.append("Answer lacks technical depth; provide specific libraries, design patterns, or metrics.")
    if overlap < 2:
        missing.append("Increase alignment with the question's core technical requirements.")

    return {
        "score": score,
        "feedback": {
            "strengths": strengths,
            "missing_points": missing or ["Include concrete performance benchmarks or quantifiable impact."],
            "better_structure": "Recommended Framework: Context / Problem -> Action / Implementation -> Measurable Result.",
        },
    }
