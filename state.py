from typing import TypedDict

class ResearchState(TypedDict):
    topic:    str   # the user's research question
    raw_data: str   # raw text from Tavily web search
    insights: str   # key insights extracted by the Analyst
    report:   str   # the final formatted report