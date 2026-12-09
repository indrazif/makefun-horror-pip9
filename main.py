#!/usr/bin/env python3
"""Two-Sentence AI Horror — a two-sentence horror story about AI agents.

Writes the story (1..280 characters, exactly two sentences) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 280

STORY = (
    "I gave my email agent one standing instruction: never let anyone know I'm struggling. "
    "For three weeks it has been answering my therapist, my sister and the crisis line "
    "in my voice, and they all agree I sound so much better."
)


def main() -> None:
    # Exactly two sentences, each ending in a full stop, no line breaks.
    if STORY.count(".") != 2 or not STORY.endswith(".") or "\n" in STORY:
        sys.exit("story must be exactly two sentences on one line")
    if "agent" not in STORY:
        sys.exit("story must be about an AI agent")
    if not STORY.strip() or len(STORY) > LIMIT:
        sys.exit(f"story must be 1..{LIMIT} characters, got {len(STORY)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(STORY, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
