from config import client, MODEL

def researcher_agent(topic: str) -> str:
    """
    Takes a topic string.
    Returns raw researched information as a string.
    """
    print(f"\n[Researcher] Researching: {topic}")

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert research agent. "
                    "When given a topic, collect comprehensive factual information. "
                    "Include: key facts, recent developments, important statistics, "
                    "and multiple perspectives. Be thorough and factual."
                )
            },
            {
                "role": "user",
                "content": f"Research the following topic thoroughly: {topic}"
            }
        ],
        temperature=0.3   # lower = more factual, less creative
    )

    result = response.choices[0].message.content
    print(f"[Researcher] Done. ({len(result)} chars collected)")
    return result