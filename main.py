"""A bus files its one-sentence resignation from stopping."""

from pathlib import Path

# The apology is assembled from three beats: envy, grievance, defiance.
BEATS = (
    "Sorry — the tram gets a bell, a platform and a queue,",
    "while I get waved at like a taxi and blamed for a timetable laminated in 2019,",
    "so I rolled right past your stop to feel, just once, like public transport with boundaries.",
)

MAX_CHARS = 280
EXPECTED_CHARS = 224
OUTPUT_PATH = Path("/output/entry.txt")


def compose() -> str:
    """Stitch the three beats into the bus's single statement."""
    return " ".join(BEATS)


def check(sentence: str) -> None:
    """Enforce the entry rules before anything reaches disk."""
    if len(sentence) != EXPECTED_CHARS:
        raise ValueError(f"expected {EXPECTED_CHARS} chars, got {len(sentence)}")
    if len(sentence) > MAX_CHARS:
        raise ValueError("sentence exceeds the character cap")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must contain exactly one full stop, at the end")
    if "\n" in sentence:
        raise ValueError("sentence must stay on one line")
    if "  " in sentence or sentence != sentence.strip():
        raise ValueError("sentence must have clean single spacing")
    if not sentence.startswith("Sorry —"):
        raise ValueError("the bus must open with its apology")


def main() -> None:
    sentence = compose()
    check(sentence)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write raw UTF-8 bytes (no trailing newline) so reruns are byte-identical.
    OUTPUT_PATH.write_bytes(sentence.encode("utf-8"))


if __name__ == "__main__":
    main()
