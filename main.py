from agents.researcher import researcher_agent
from agents.analyst    import analyst_agent
from agents.writer     import writer_agent

def run_pipeline(topic: str) -> str:
    print(f"\n{'='*50}")
    print(f"Starting Multi-Agent Research Pipeline")
    print(f"Topic: {topic}")
    print(f"{'='*50}")

    # Step 1 — Research
    raw_data = researcher_agent(topic)

    # Step 2 — Analyse
    insights = analyst_agent(raw_data)

    # Step 3 — Write
    report = writer_agent(insights, topic)

    print(f"\n{'='*50}")
    print("Pipeline Complete!")
    print(f"{'='*50}\n")

    return report

if __name__ == "__main__":
    topic  = input("Enter research topic: ")
    report = run_pipeline(topic)

    print("\n" + "="*50)
    print("FINAL REPORT")
    print("="*50)
    print(report)

    # Save to file
    with open("report.md", "w") as f:
        f.write(report)
    print("\nReport saved to report.md")