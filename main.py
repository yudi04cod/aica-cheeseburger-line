#!/usr/bin/env python3
"""Entry for make.fun competition u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27."""
import os
from pathlib import Path

TEXT = 'Toast bun, sear 45g beef patty with salt, melt American cheese, add pickle, onion, ketchup, mustard; wrap 1 minute so it steams like the classic.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
