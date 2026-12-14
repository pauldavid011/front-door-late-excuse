"""Write the one-line late excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late; my front door kept asking if I was sure, "
    "and honestly, it raised some good points."
)


def main() -> None:
    # Gate: one single sentence, 1-160 characters, not only white space.
    if not 1 <= len(LINE) <= 160 or not LINE.strip() or "\n" in LINE:
        raise SystemExit("entry line fails the 1-160 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
