import logging
from state import ResearchState
from config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

logger = logging.getLogger(__name__)

def analyst_node(state: ResearchState) -> dict:
    """
    LangGraph node — Analyst Agent.
    
    """
    logger.info("Analyst agent started")

    try:
        raw_data = state["raw_data"]
        logger.info(f"Analysing raw data ({len(raw_data)} chars)")

        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.3,
            api_key=OPENAI_API_KEY
        )

        messages = [
            SystemMessage(content=(
                "You are an expert research analyst. "
                "Given raw research data, extract the most important insights. "
                "Structure them as clear, numbered key points."
            )),
            HumanMessage(content=f"Extract key insights from this data:\n\n{raw_data}")
        ]

        response = llm.invoke(messages)
        insights = response.content

        logger.info(f"Analyst done. ({len(insights)} chars extracted)")
        return {"insights": insights}

    except Exception as e:
        logger.error(f"Analyst agent failed: {e}")
        return {"insights": ""}