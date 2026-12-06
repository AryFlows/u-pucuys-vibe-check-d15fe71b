"""Vibe Check entry: writes one honest line about our codebase."""

import os
from pathlib import Path

ENTRY = (
    "Our vibe is process_invoice_REAL2() living in "
    "billing_FINAL_v7_use_this_one.py under a March 2021 comment saying "
    "'temporary hack, fix by Friday,' and it still runs every invoice."
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    # Exactly one sentence: no sentence break before the final period.
    # Filenames like billing_FINAL_v7_use_this_one.py contain ".py",
    # which is not a sentence break, so only ". " counts here.
    if ". " in text[:-1]:
        raise ValueError("entry must be exactly one sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(len(text))


if __name__ == "__main__":
    main()
