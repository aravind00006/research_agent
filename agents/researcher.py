import logging
from tavily import TavilyClient
from config import TAVILY_API_KEY
from state import ResearchState

logger = logging.getLogger(__name__)


def researcher_node(state: ResearchState) -> dict:
    """
    LangGraph node — Researcher Agent.
    """
    logger.info("Researcher agent started")

    try:
        topic = state["topic"]
        logger.info(f"Searching web for: {topic}")

        client = TavilyClient(api_key=TAVILY_API_KEY)
        response = client.search(topic, max_results=5)

        results = response["results"]
        raw_data = "\n\n".join([r["content"] for r in results])

        logger.info(f"Researcher done. ({len(raw_data)} chars collected)")
        return {"raw_data": raw_data}

    except Exception as e:
        logger.error(f"Researcher agent failed: {e}")
        return {"raw_data": ""}