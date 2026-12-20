"""Explainable, dependency-free feedback analysis primitives."""

import re
from collections import Counter
from itertools import combinations

from .models import AnalyzedFeedback, DuplicatePair, Feedback

TOPIC_TERMS = {
    "accessibility": {"accessible", "accessibility", "screen reader", "keyboard", "contrast", "captions"},
    "billing": {"bill", "billing", "invoice", "payment", "refund", "price", "subscription", "charged"},
    "integrations": {"integration", "connect", "sync", "api", "webhook", "slack", "export"},
    "mobile": {"mobile", "android", "ios", "iphone", "phone", "tablet", "app"},
    "performance": {"slow", "speed", "latency", "loading", "freeze", "crash", "performance"},
    "reliability": {"broken", "error", "failed", "failure", "bug", "outage", "unstable"},
    "usability": {"confusing", "hard", "difficult", "workflow", "interface", "navigation", "search"},
}

BLOCKER_TERMS = {"blocked", "cannot", "can't", "unable", "crash", "broken", "outage", "urgent"}
TIME_TERMS = {"today", "asap", "deadline", "immediately", "launch", "critical"}
TOKEN_RE = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")
STOP_WORDS = {"the", "and", "for", "that", "this", "with", "from", "have", "would", "could", "please", "need", "want", "when", "there", "after", "into", "our", "their", "your", "about", "because", "but", "just", "very", "not", "are", "was", "were", "can", "how", "what", "it", "to", "of", "in", "on", "a", "an", "is", "as", "be", "my", "we", "i", "do", "does", "or", "if"}


def tokens(text: str) -> set[str]:
    """Return normalized, informative tokens for lightweight comparisons."""
    return {word for word in TOKEN_RE.findall(text.lower()) if len(word) > 1 and word not in STOP_WORDS}


def classify_topic(text: str) -> str:
    """Choose the topic with the most matching terms; ties are deterministic."""
    lowered = text.lower()
    counts = {topic: sum(1 for term in terms if term in lowered) for topic, terms in TOPIC_TERMS.items()}
    best = max(counts, key=lambda topic: (counts[topic], topic))
    return best if counts[best] else "other"


def score_urgency(text: str) -> tuple[int, tuple[str, ...]]:
    """Score urgency from 1 to 5 and return the signals behind the score."""
    words = set(TOKEN_RE.findall(text.lower()))
    reasons: list[str] = []
    blockers = words & BLOCKER_TERMS
    time_signals = words & TIME_TERMS
    if blockers:
        reasons.append("blocker language: " + ", ".join(sorted(blockers)))
    if time_signals:
        reasons.append("time-sensitive language: " + ", ".join(sorted(time_signals)))
    score = min(5, 1 + min(2, len(blockers)) + (2 if time_signals else 0))
    if not reasons:
        reasons.append("no explicit urgency signals")
    return score, tuple(reasons)


def analyze(items: list[Feedback]) -> list[AnalyzedFeedback]:
    return [AnalyzedFeedback(item, classify_topic(item.text), *score_urgency(item.text)) for item in items]


def duplicate_pairs(items: list[Feedback], threshold: float = 0.58) -> list[DuplicatePair]:
    """Find likely repeated records using Jaccard similarity over normalized tokens."""
    prepared = [(item, tokens(item.text)) for item in items]
    pairs: list[DuplicatePair] = []
    for (left, a), (right, b) in combinations(prepared, 2):
        if not a or not b:
            continue
        similarity = len(a & b) / len(a | b)
        if similarity >= threshold:
            pairs.append(DuplicatePair(left, right, similarity))
    return sorted(pairs, key=lambda pair: (-pair.similarity, pair.left.id, pair.right.id))


def topic_counts(items: list[AnalyzedFeedback]) -> Counter[str]:
    return Counter(item.topic for item in items)
