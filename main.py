"""Write the honest restart popup to entry.txt (192 of 199 characters)."""

import os
from pathlib import Path

LINE = (
    "Restart required: I waited until your daughter's 6:30 p.m. recital "
    "stream, 47 unsaved tabs, and a half-typed 'congrats' to install the "
    "update I downloaded Tuesday; 'Later' now means 4 minutes."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
