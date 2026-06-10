"""LLM service interface – provider-agnostic."""
from app.core.config import settings


class LLMService:
    """Thin wrapper around LLM providers (OpenAI, Gemini, etc.)."""

    async def embed(self, text: str) -> list[float]:
        """Return 1536-dim embedding for text."""
        raise NotImplementedError

    async def generate(self, system: str, user: str) -> str:
        """Return model completion."""
        raise NotImplementedError

    async def score_match(self, resume_text: str, job_description: str) -> float:
        """Return 0-1 match score between resume and job."""
        raise NotImplementedError
