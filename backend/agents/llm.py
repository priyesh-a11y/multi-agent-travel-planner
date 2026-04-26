import os
from crewai import LLM


def create_groq_llm() -> LLM:
    """
    Create Groq LLM instance using CrewAI-compatible format.
    """
    return LLM(
        model="groq/llama-3.1-8b-instant",
        temperature=0.7,
        timeout=300,
        api_key=os.getenv("GROQ_API_KEY"),
    )