"""An assistant who preaches self-care and books dentists at 3 a.m."""

import os
from pathlib import Path

JOKE = (
    "My AI assistant reminded me to hydrate, stretch, and forgive "
    "myself \u2014 then confidently booked my dentist for 3 a.m."
)


def where_to_write() -> Path:
    base = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    base.mkdir(parents=True, exist_ok=True)
    return base / "entry.txt"


def main() -> None:
    target = where_to_write()
    target.write_text(JOKE + "\n", encoding="utf-8")
    print("assistant line written to", target)


if __name__ == "__main__":
    main()
