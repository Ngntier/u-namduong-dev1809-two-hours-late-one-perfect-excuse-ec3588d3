"""Two-hours-late excuse emitter (dream-shift edition)."""

import os
from pathlib import Path


def dream_shift_apology() -> str:
    fragments = [
        "Boss, sorry\u2014I snoozed my alarm inside my dream,",
        "clocked in there, worked a full shift,",
        "then woke up here two hours late.",
    ]
    return " ".join(fragments)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(
        dream_shift_apology() + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
