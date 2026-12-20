"""Small domain types shared by the analysis pipeline."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Feedback:
    id: str
    text: str
    date: str = ""
    source: str = ""


@dataclass(frozen=True)
class AnalyzedFeedback:
    feedback: Feedback
    topic: str
    urgency: int
    reasons: tuple[str, ...]


@dataclass(frozen=True)
class DuplicatePair:
    left: Feedback
    right: Feedback
    similarity: float
