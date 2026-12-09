import json
import re
from typing import Any, Dict, List, Optional
import httpx

from app.config import settings


class GeminiService:
    def __init__(self) -> None:
        self.api_key = settings.gemini_api_key
        self.model = settings.gemini_model or "gemini-3-flash-preview"
        # Candidate model endpoints in order of preference
        self.candidate_models = list(dict.fromkeys([
            self.model,
            "gemini-3-flash-preview",
            "gemini-3.5-flash",
            "gemini-2.5-flash",
            "gemini-flash-latest"
        ]))

    @property
    def enabled(self) -> bool:
        return bool(self.api_key)

    async def _post_generate(self, prompt: str, timeout_sec: float = 16.0) -> Optional[str]:
        """Post a generateContent request to Gemini API, trying primary then fallback models."""
        if not self.enabled:
            return None

        body = {"contents": [{"parts": [{"text": prompt}]}]}
        params = {"key": self.api_key}

        for model_name in self.candidate_models:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
            try:
                async with httpx.AsyncClient(timeout=timeout_sec) as client:
                    response = await client.post(url, params=params, json=body)
                    if response.status_code == 200:
                        data = response.json()
                        candidates = data.get("candidates", [])
                        if candidates:
                            parts = candidates[0].get("content", {}).get("parts", [])
                            if parts and "text" in parts[0]:
                                return parts[0]["text"].strip()
            except Exception:
                continue
        return None

    def _clean_and_parse_json(self, raw_text: str) -> Optional[dict]:
        """Strip markdown code fences and load json safely."""
        if not raw_text:
            return None
        clean = re.sub(r"^```(?:json)?\s*", "", raw_text, flags=re.MULTILINE)
        clean = re.sub(r"\s*```$", "", clean, flags=re.MULTILINE).strip()
        try:
            return json.loads(clean)
        except Exception:
            # Fallback: search for first { and last }
            start = clean.find("{")
            end = clean.rfind("}")
            if start != -1 and end != -1 and end > start:
                try:
                    return json.loads(clean[start:end+1])
                except Exception:
                    pass
            return None

    async def maybe_enhance_json(self, instruction: str, base_payload: dict) -> dict:
        if not self.enabled:
            return {"provider": "mock", "content": base_payload}

        prompt = (
            "Return STRICT JSON only. Do NOT include markdown code blocks or preamble. "
            "Improve this draft output while keeping exact top-level keys. "
            f"Instruction: {instruction}. Draft: {json.dumps(base_payload)}"
        )
        raw_text = await self._post_generate(prompt)
        parsed = self._clean_and_parse_json(raw_text) if raw_text else None
        if parsed and isinstance(parsed, dict):
            return {"provider": "gemini", "content": parsed}
        return {"provider": "mock", "content": base_payload}

    async def generate_contextual_interview_questions(
        self,
        resume_skills: List[str],
        resume_text: str,
        jd_text: str,
        missing_skills: List[str],
        num_per_category: int = 3
    ) -> Dict[str, Any]:
        """
        Generate in-depth mock interview questions customized to candidate's background and JD gaps.
        """
        from app.services.analysis_service import generate_mock_questions

        fallback = generate_mock_questions(
            resume_skills=resume_skills,
            jd_text=jd_text,
            per_category=num_per_category,
            missing_skills=missing_skills
        )

        if not self.enabled:
            return {"provider": "mock", "questions": fallback}

        skills_str = ", ".join(resume_skills[:12]) if resume_skills else "General Software Development"
        gaps_str = ", ".join(missing_skills[:10]) if missing_skills else "None explicitly detected"
        jd_summary = jd_text[:1200] if jd_text else "Target Software Engineering Role"

        prompt = f"""You are a Principal Software Engineer and hiring manager conducting a technical interview.
Generate a structured, in-depth mock interview question set specifically tailored to this candidate and target role:

Candidate's Verified Skills: {skills_str}
Candidate's Resume Context:
\"\"\"{resume_text[:900]}\"\"\"

Target Job Description:
\"\"\"{jd_summary}\"\"\"

Detected Competency Gaps (Required by JD but missing/weak on Resume):
{gaps_str}

Please generate exactly {num_per_category} questions for each of the following 3 categories:
1. "technical": Probing questions. Test the candidate's deep technical understanding of their claimed skills ({skills_str[:50]}), AND explicitly evaluate how they would ramp up on or implement solutions for the missing skills required by the job ({gaps_str[:50]}).
2. "project_based": Architectural, debugging, and system design questions grounded in their projects and scaling requirements of the role.
3. "hr": Behavioral and situational questions following the STAR method (team collaboration, handling technical trade-offs, agile sprint delivery).

Return STRICT JSON only matching this schema without markdown code blocks:
{{
  "technical": ["Question 1", "Question 2", "Question 3"],
  "project_based": ["Question 1", "Question 2", "Question 3"],
  "hr": ["Question 1", "Question 2", "Question 3"]
}}
"""

        raw_text = await self._post_generate(prompt)
        parsed = self._clean_and_parse_json(raw_text) if raw_text else None

        if parsed and isinstance(parsed, dict) and "technical" in parsed and "project_based" in parsed and "hr" in parsed:
            # Ensure each category has non-empty list of strings
            final_q = {
                "technical": [str(q) for q in parsed.get("technical", []) if str(q).strip()][:num_per_category] or fallback["technical"],
                "project_based": [str(q) for q in parsed.get("project_based", []) if str(q).strip()][:num_per_category] or fallback["project_based"],
                "hr": [str(q) for q in parsed.get("hr", []) if str(q).strip()][:num_per_category] or fallback["hr"],
                "jd_context": jd_text[:220] if jd_text else ""
            }
            return {"provider": "gemini", "questions": final_q}

        return {"provider": "mock", "questions": fallback}


gemini_service = GeminiService()
