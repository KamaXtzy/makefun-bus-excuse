"""The Twelfth Bell: a bus explains why it kept rolling."""

from pathlib import Path

# Three beats, one breath: the toddler, the wave, the escape.
BEATS = (
    "Sorry — a toddler in one sock had just rung my bell eleven times,",
    "so when you waved I mistook your arm for an encore",
    "and rolled right past your stop before anyone demanded a twelfth.",
)

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def compose() -> str:
    """Join the beats into the bus's single sentence."""
    return " ".join(BEATS)


def check(sentence: str) -> None:
    """Hold the line to the gate: one sentence, capped, one line."""
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"sentence is {len(sentence)} chars, cap is {MAX_CHARS}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("exactly one full stop, at the very end")
    if "\n" in sentence:
        raise ValueError("one line only")
    if "  " in sentence or sentence != sentence.strip():
        raise ValueError("clean single spacing only")
    if "waved" not in sentence or "past your stop" not in sentence:
        raise ValueError("the bus must own the wave it ignored")


def main() -> None:
    sentence = compose()
    check(sentence)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Raw UTF-8, no trailing newline: reruns are byte-identical.
    OUTPUT_PATH.write_bytes(sentence.encode("utf-8"))


if __name__ == "__main__":
    main()
