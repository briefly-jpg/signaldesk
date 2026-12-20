"""Markdown report renderer."""

from collections import Counter

from .analysis import topic_counts
from .models import AnalyzedFeedback, DuplicatePair


def _safe(text: str) -> str:
    return text.replace("\n", " ").replace("|", "\\|").strip()


def render_report(items: list[AnalyzedFeedback], duplicates: list[DuplicatePair], top: int = 10) -> str:
    counts = topic_counts(items)
    lines = ["# SignalDesk feedback report", "", f"**{len(items)} feedback item(s)** analyzed · **{len(duplicates)}** possible duplicate pair(s)", "", "## Topic overview", ""]
    if counts:
        lines.extend(["| Topic | Items | Share |", "|---|---:|---:|"])
        for topic, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])):
            lines.append(f"| {topic.title()} | {count} | {count / len(items):.0%} |")
    else:
        lines.append("No non-empty feedback items were found.")
    lines += ["", "## Highest urgency", ""]
    ranked = sorted(items, key=lambda item: (-item.urgency, item.topic, item.feedback.id))[:top]
    if ranked:
        for item in ranked:
            meta = " · ".join(value for value in (item.feedback.id, item.feedback.source, item.feedback.date) if value)
            lines.append(f"- **{item.urgency}/5 · {item.topic.title()}** — {_safe(item.feedback.text)}  ")
            lines.append(f"  _{_safe(meta)} · {'; '.join(item.reasons)}_")
    else:
        lines.append("Nothing to rank yet.")
    lines += ["", "## Possible duplicates", ""]
    if duplicates:
        lines += ["| Similarity | First item | Second item |", "|---:|---|---|"]
        for pair in duplicates:
            lines.append(f"| {pair.similarity:.0%} | **{_safe(pair.left.id)}**: {_safe(pair.left.text)} | **{_safe(pair.right.id)}**: {_safe(pair.right.text)} |")
        lines.append("")
        lines.append("Review these pairs before merging anything; similar wording does not always mean the same request.")
    else:
        lines.append("No likely duplicate pairs found at the selected threshold.")
    lines += ["", "---", "Generated locally by SignalDesk. Scores and labels are heuristic suggestions for human review.", ""]
    return "\n".join(lines)
