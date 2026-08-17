from config import client, MODEL

def analyst_agent(raw_data: str) -> str:
    """
    Takes raw research data.
    Returns structured key insights as a string.
    """
    print(f"\n[Analyst] Analysing data...")

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a senior analyst agent. "
                    "You receive raw research data and extract the most important insights. "
                    "Structure your output as: "
                    "1. Key Findings (3-5 bullet points) "
                    "2. Important Statistics "
                    "3. Main Trends "
                    "4. Potential Implications "
                    "Be concise and analytical."
                )
            },
            {
                "role": "user",
                "content": f"Analyse this research and extract key insights:\n\n{raw_data}"
            }
        ],
        temperature=0.2   # very factual — analyst must not hallucinate
    )

    result = response.choices[0].message.content
    print(f"[Analyst] Done. Insights extracted.")
    return result