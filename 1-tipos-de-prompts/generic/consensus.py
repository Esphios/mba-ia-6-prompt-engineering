"""Pure helpers for exact-text self-consistency voting."""
from collections import Counter

ABSTAIN = "I can't find a consistent answer"


def extract_answer(text: str, marker: str) -> str | None:
    if not marker or not marker.strip() or "\n" in marker or "\r" in marker:
        raise ValueError("answer marker must be nonempty and single-line")
    matches = [line.strip()[len(marker):].strip() for line in text.splitlines()
               if line.strip().startswith(marker)]
    return matches[0] if len(matches) == 1 and matches[0] else None


def choose_answer(answers: list[str | None]) -> tuple[str, Counter[str]]:
    """Require a strict majority of all requested samples; invalids abstain."""
    if not answers:
        raise ValueError("at least one sample is required")
    counts = Counter(answer for answer in answers if answer)
    if not counts:
        return ABSTAIN, counts
    chosen, votes = counts.most_common(1)[0]
    return (chosen if votes * 2 > len(answers) else ABSTAIN), counts
