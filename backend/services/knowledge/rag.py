"""
RAG DISABLED VERSION
Safe fallback when no embedding API is available.
"""

import logging
from typing import Optional

logger = logging.getLogger(__name__)


class RAGService:
    """Fallback RAG service (disabled)."""

    def __init__(self, *args, **kwargs):
        logger.info("RAG is disabled (no API key provided)")

    def query(self, query: str, destination: Optional[str] = None, k: int = 3) -> str:
        """Return basic fallback knowledge instead of crashing."""
        
        destination_text = f" for {destination}" if destination else ""

        return (
            f"Basic travel knowledge{destination_text}:\n\n"
            "- Check visa requirements based on nationality\n"
            "- Best time to visit depends on season\n"
            "- Use local transport or metro for convenience\n"
            "- Try local cuisine and explore cultural spots\n"
            "- Always check safety and travel advisories\n"
        )