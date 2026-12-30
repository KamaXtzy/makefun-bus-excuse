"""One-sentence excuse, spoken by the bus itself."""

import os

EXCUSE = (
    "Sorry, I did see you waving, but I was checking my freshly washed "
    "reflection in the pharmacy window and honestly thought you were "
    "applauding, so I took a little victory lap right past your stop."
)


def check(text: str) -> str:
    """Keep the gate happy: one sentence, 1-280 characters, bus speaking."""
    if not 1 <= len(text) <= 280:
        raise ValueError("excuse must be 1-280 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    return text


def main() -> None:
    excuse = check(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(excuse)


if __name__ == "__main__":
    main()
