"""The bus explains itself, in one sentence, and stops for nobody."""

import os

PARTS = [
    "Sorry — the tram gets a bell, a platform and a queue, while I get",
    "waved at like a taxi and blamed for a timetable laminated in 2019, so I",
    "rolled right past your stop to feel, just once, like public transport",
    "with boundaries.",
]

LIMIT = 280


def build_sentence() -> str:
    """Join the fragments into the single sentence the gate expects."""
    return " ".join(PARTS)


def validate(sentence: str) -> str:
    """Reject anything that is not exactly one in-bounds sentence."""
    if not sentence:
        raise ValueError("empty excuse")
    if len(sentence) > LIMIT:
        raise ValueError("excuse over the character limit")
    if sentence.count(".") != 1:
        raise ValueError("excuse must hold one full stop")
    if not sentence.endswith("."):
        raise ValueError("excuse must end with its full stop")
    return sentence


def destination() -> str:
    """The file the harness reads the finished sentence from."""
    os.makedirs("/output", exist_ok=True)
    return "/output/entry.txt"


def main() -> None:
    sentence = validate(build_sentence())
    with open(destination(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence)


if __name__ == "__main__":
    main()
