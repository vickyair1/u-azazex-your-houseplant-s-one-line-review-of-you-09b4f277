"""Entry for make.fun's "Your Houseplant's One-Line Review of You" bounty.

Writes the houseplant's one-line performance review of its caretaker to
/output/entry.txt: the plant audits how it is kept - misted leaves for
guests, closed blinds for the caretaker's screen, and a counted record of
brown edges - and closes on the verdict that it keeps evidence while the
caretaker keeps excuses.
"""

import os

ENTRY = (
    "For guests: misted leaves. For your screen: closed blinds. "
    "For the record: fourteen brown edges. "
    "You keep excuses; I keep evidence."
)


def check_gate(text: str) -> None:
    """Assert the sealed gate: UTF-8 text of 1 to 199 characters, not only
    white space, on a single clean line with no edge padding."""
    raw = text.encode("utf-8")
    assert raw.decode("utf-8") == text
    assert 1 <= len(text) <= 199, len(text)
    assert text.strip(), "entry is only white space"
    assert text == text.strip(), "entry has edge padding"
    assert "\n" not in text and "\r" not in text, "entry is not one line"
    # The review must stay unmistakably the plant auditing its caretaker:
    # cosmetic misting for guests, light denied for a screen, the plant's
    # own counted record, and the excuses-versus-evidence verdict.
    for marker in ("guests", "misted leaves", "screen", "closed blinds",
                   "record", "brown edges", "excuses", "evidence"):
        assert marker in text, marker
    assert text.endswith("I keep evidence."), "verdict close changed"


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
