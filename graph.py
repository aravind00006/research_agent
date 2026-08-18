import logging
from langgraph.graph import StateGraph, START, END
from state import ResearchState
from agents.researcher import researcher_node
from agents.analyst import analyst_node
from agents.writer import writer_node

logger = logging.getLogger(__name__)

# 1. Create the graph
graph = StateGraph(ResearchState)

# 2. Add nodes
graph.add_node("researcher", researcher_node)
graph.add_node("analyst",    analyst_node)
graph.add_node("writer",     writer_node)

# 3. Add edges
graph.add_edge(START,        "researcher")
graph.add_edge("researcher", "analyst")
graph.add_edge("analyst",    "writer")
graph.add_edge("writer",     END)

# 4. Compile
app = graph.compile()
logger.info("LangGraph pipeline compiled — researcher → analyst → writer")