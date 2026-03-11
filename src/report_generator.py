import os
from datetime import datetime


def generate_report(data: dict, output_path: str) -> None:
    """Generate a markdown analyst summary from extracted transcript data."""
    company = data.get("company", "Unknown Company")
    quarter = data.get("quarter", "Unknown Quarter")
    sentiment = data.get("sentiment", "N/A").upper()
    management_outlook = data.get("management_outlook", "_No outlook extracted._")
    key_metrics = data.get("key_metrics", {})
    guidance_changes = data.get("guidance_changes", [])
    risks = data.get("risks", [])
    analyst_questions = data.get("analyst_questions", [])

    lines = [
        f"# Earnings Analysis: {company} — {quarter}",
        f"\n_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_",
        "\n---",
        "\n## Overall Sentiment",
        f"**{sentiment}**",
        "\n## Key Metrics",
    ]

    if key_metrics:
        for metric, value in key_metrics.items():
            lines.append(f"- **{metric}**: {value}")
    else:
        lines.append("_No key metrics extracted._")

    lines += [
        "\n## Management Outlook",
        management_outlook,
        "\n## Guidance Changes",
    ]

    if guidance_changes:
        for item in guidance_changes:
            lines.append(f"- {item}")
    else:
        lines.append("_No guidance changes noted._")

    lines.append("\n## Key Risks")
    if risks:
        for risk in risks:
            lines.append(f"- {risk}")
    else:
        lines.append("_No risks identified._")

    lines.append("\n## Analyst Q&A Topics")
    if analyst_questions:
        for q in analyst_questions:
            analyst = q.get("analyst", "Unknown")
            topic = q.get("topic", "Unknown")
            lines.append(f"- **{analyst}**: {topic}")
    else:
        lines.append("_No analyst questions extracted._")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
