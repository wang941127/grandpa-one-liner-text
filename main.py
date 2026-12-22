"""Write the funniest one-line text a grandpa would send."""

from pathlib import Path

# Grandpa reporting in: a salad defended, glasses found where they
# always were. Short, dry, and exactly how the family chat reads.
LINE = (
    "Tell your mother I ate the salad. The bacon in it was a garnish. "
    "Also I found my glasses, they were on my head, same place as "
    "last Tuesday."
)


MAX_CHARS = 200  # gate limit from RULES.txt


def check(text: str) -> None:
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= MAX_CHARS, f"{len(text)} chars exceeds {MAX_CHARS}"
    assert "  " not in text, "entry must not contain double spaces"
    assert text == text.strip(), "entry must not have padding spaces"


def main() -> None:
    check(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
