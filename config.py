import os
import logging
from dotenv import load_dotenv

load_dotenv()

# Read all API keys from environment
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")

# LangSmith tracing settings
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "research-agent-v2"
os.environ["LANGSMITH_API_KEY"] = LANGSMITH_API_KEY or ""  

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler('agent_logs.txt'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
logger.info('Config loaded — API keys and logging ready')