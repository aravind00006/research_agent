import logging
from graph import app

logger = logging.getLogger(__name__)

def agent_pipeline(topic: str):
    logger.info(f"Pipeline starting for topic: {topic}")
    result = app.invoke({"topic": topic})
    logger.info("Pipeline complete")
    return result

if __name__ == "__main__":
    topic = input("Enter a research topic: ")
    result = agent_pipeline(topic)
    with open("report.md", "w") as f:
        f.write(result["report"])
    logger.info("Report saved to report.md")