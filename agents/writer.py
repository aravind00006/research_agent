import logging
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from config import OPENAI_API_KEY
from state import ResearchState

logger = logging.getLogger(__name__)


def writer_node(state: ResearchState) -> dict:
    """
    LangGraph node — Writer Agent.
    """
    logger.info("Writer agent started")

    try:
        topic = state["topic"]
        insights = state["insights"]
        logger.info(f"Writing report for topic: {topic} ({len(insights)} chars of insights)")

        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.6,
            api_key=OPENAI_API_KEY
        )

        messages = [
            SystemMessage(content=(
                "You are an expert report writer. "
                "Given a research topic and key insights, write a well-structured, "
                "professional research report with clear sections and conclusions."
            )),
            HumanMessage(content=(
                f"Topic: {topic}\n\n"
                f"Key Insights:\n{insights}\n\n"
                "Write a professional research report based on the above."
            ))
        ]

        response = llm.invoke(messages)
        report = response.content

        logger.info(f"Writer done. ({len(report)} chars generated)")
        return {"report": report}

    except Exception as e:
        logger.error(f"Writer agent failed: {e}")
        return {"report": ""}