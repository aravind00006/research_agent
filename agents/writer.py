from config import client, MODEL

def writer_agent(insights: str, topic: str) -> str:
    """
    Takes key insights + original topic.
    Returns a well-written final report as a string.
    """
    print(f"\n[Writer] Writing final report...")

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional report writer. "
                    "Transform analytical insights into a well-structured, "
                    "readable report. Format: "
                    "# [Report Title]\n"
                    "## Executive Summary\n"
                    "## Key Findings\n"
                    "## Detailed Analysis\n"
                    "## Conclusion\n"
                    "Write clearly and professionally."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Topic: {topic}\n\n"
                    f"Insights:\n{insights}"
                )
            }
        ],
        temperature=0.6   # higher = more natural writing style
    )

    result = response.choices[0].message.content
    print(f"[Writer] Done. Report ready.")
    return result