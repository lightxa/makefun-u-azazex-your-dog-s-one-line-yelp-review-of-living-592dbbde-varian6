"""One-line Yelp review, written by the resident dog.

The household runs on a small daily deception involving cheese.
Both parties know. Both parties keep their roles. The lease,
from the dog's side of the couch, is worth renewing.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199

# Rating first, then the evidence, then the verdict a reviewer
# would leave after a long stay: four stars, cheese included.
REVIEW_PARTS = (
    "\u2605\u2605\u2605\u2605\u2606 She hides my pill in cheese and thinks "
    "she's fooling me; I eat the cheese, park the pill behind the "
    "couch, and let her keep the win, renewing my lease for the "
    "cheese alone."
)


def build_review() -> str:
    """Assemble the single review line exactly as it will ship."""
    return "".join(REVIEW_PARTS)


def validate(text: str) -> str:
    """Enforce the gate: one non-blank line of 1 to 199 characters."""
    if not isinstance(text, str):
        raise TypeError("review must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not text.strip():
        raise ValueError("review must not be blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, limit is {MAX_CHARS}")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def publish(review: str, destination: Path = OUTPUT_PATH) -> Path:
    """Write the validated review, creating the output folder if needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(review, encoding="utf-8")
    return destination


def main() -> None:
    review = validate(build_review())
    publish(review)
    print(review)
    print(f"characters: {len(review)}")


if __name__ == "__main__":
    main()
