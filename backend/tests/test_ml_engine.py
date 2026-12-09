import pytest
from app.services.ml_engine import (
    compute_calibrated_ats_score,
    compute_tfidf_similarity,
    extract_sections_structured,
    extract_skills_robust,
    match_resume_to_job_description,
)
from app.services.analysis_service import evaluate_answer


def test_substring_boundary_isolation():
    """Verify that substring containment false positives are eliminated."""
    text = "Candidate is proficient in JavaScript, PostgreSQL, and GraphQL. No Python background."
    skills = extract_skills_robust(text)
    
    assert "Javascript" in skills
    assert "Postgresql" in skills
    assert "Graphql" in skills
    assert "Python" in skills
    # 'Java' must not be matched as substring of 'JavaScript'
    assert "Java" not in skills
    # 'Sql' must not be matched as substring of 'Postgresql'
    assert "Sql" not in skills


def test_comprehensive_taxonomy_extraction():
    """Verify multi-domain tech skill extraction across AI/ML, Cloud, Databases."""
    sample_text = """
    TECHNICAL SKILLS
    Languages: Python, Go, TypeScript, Rust
    Frameworks: React, FastAPI, PyTorch, Docker, Kubernetes
    Databases & Cloud: Redis, MongoDB, AWS, Terraform
    """
    skills = extract_skills_robust(sample_text)
    expected = ["Python", "Go", "Typescript", "Rust", "React", "Fastapi", "Pytorch", "Docker", "Kubernetes", "Redis", "Mongodb", "Aws", "Terraform"]
    for s in expected:
        assert s in skills, f"Expected {s} to be extracted from taxonomy."


def test_tfidf_cosine_similarity():
    """Verify vector space model computes bounded cosine similarity."""
    doc1 = "Senior Machine Learning Engineer specializing in PyTorch, deep learning, NLP, and model deployment."
    doc2 = "Hiring Machine Learning Engineer with deep learning and NLP experience in PyTorch."
    doc3 = "Graphic designer proficient in Photoshop, Illustrator, and digital marketing."

    sim_high = compute_tfidf_similarity(doc1, doc2)
    sim_low = compute_tfidf_similarity(doc1, doc3)

    assert 0.0 <= sim_high <= 1.0
    assert 0.0 <= sim_low <= 1.0
    assert sim_high > sim_low, "Related technical profiles should yield higher cosine similarity than unrelated ones."


def test_hybrid_matching_convex_combination():
    """Verify dual-stage hybrid matching aggregates lexical and semantic scores."""
    resume = "Full stack developer with React, Node.js, TypeScript, PostgreSQL, and Docker."
    jd = "Seeking Full Stack Engineer with React, TypeScript, Docker, and AWS."

    result = match_resume_to_job_description(resume, jd)
    assert "skill_match_pct" in result
    assert "semantic_match_pct" in result
    assert "hybrid_match_score" in result
    assert "missing_skills" in result
    assert "Aws" in result["missing_skills"]


def test_calibrated_ats_score_bounds():
    """Verify ATS score is properly bounded and includes explainable rationale."""
    ats = compute_calibrated_ats_score(
        lexical_pct=75.0,
        semantic_pct=80.0,
        quality_notes=["Format & Structure Optimization: Add numbers"],
        word_count=350
    )
    assert 25.0 <= ats["ats_score"] <= 96.0
    assert len(ats["rationale"]) >= 3
    assert "metric_breakdown" in ats


def test_interview_evaluation_rubric():
    """Verify interview evaluation reflects technical depth and relevance."""
    question = "How do you handle database indexing and query optimization in PostgreSQL?"
    good_answer = "In PostgreSQL, I analyze query plans using EXPLAIN ANALYZE to identify sequential scans. I then implement B-Tree or GIN indexes depending on the query workload, optimize joins, and configure connection pooling."
    vague_answer = "I just look at the database and make queries faster."

    eval_good = evaluate_answer(question, good_answer)
    eval_vague = evaluate_answer(question, vague_answer)

    assert eval_good["score"] > eval_vague["score"]
    assert len(eval_good["feedback"]["strengths"]) >= 1
