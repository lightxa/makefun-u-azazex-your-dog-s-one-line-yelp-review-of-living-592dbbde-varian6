"""Write a one-line Yelp-style review from a dog's point of view."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199

REVIEW = (
    "3/5: He read my $412 vet bill aloud, item by item, like a dinner "
    "check: 'Ear drops, worth it?' I licked one paw, sir. Still rebook: "
    "he slept on the floor beside my plastic cone all night."
)


def validate(text: str) -> str:
    """Return the review if it satisfies the competition gate."""
    if not text.strip():
        raise ValueError("review must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, outside 1..{MAX_CHARS}")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate(REVIEW) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
