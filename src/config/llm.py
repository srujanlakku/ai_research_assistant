import logging
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.language_models import BaseChatModel

logger = logging.getLogger(__name__)


def _get_groq() -> BaseChatModel:
    return ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0,
        max_retries=1,
    )


def _get_gemini() -> BaseChatModel:
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0,
        max_retries=1,
    )


def get_llm() -> BaseChatModel:
    """
    Primary: Groq
    Fallback: Gemini
    """
    try:
        llm = _get_groq()
        llm.invoke("ping")
        logger.info("Using Groq")
        return llm
    except Exception as e:
        logger.warning("Groq failed, using Gemini: %s", e)
        return _get_gemini()
