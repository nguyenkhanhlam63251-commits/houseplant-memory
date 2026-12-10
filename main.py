"""One line from a houseplant that remembers every missed watering."""

import os

ENTRY = "So glad the watering can found a new home on the shelf — I will just keep photosynthesizing out of spite while my leaves file their resignation one by one."

from pathlib import Path

ENTRY_PATH = Path("/output") / "entry.txt"
ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
ENTRY_PATH.write_text(ENTRY, encoding="utf-8")
