import os
from pathlib import Path

_PARTS = ("4 stars: superb 3am speed bump.", "Docked one for moving his face mid-zoomie.")
LINE = " ".join(_PARTS)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry length {len(text)} outside 1-120 gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8", newline="\n")
    path.chmod(0o644)


if __name__ == "__main__":
    main()
