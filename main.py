"""Agents vs Humans: One Sentence on Who Ships Better Apps — make.fun."""
import os

ENTRY = (
    "Humans will still ship better everyday apps by the end of 2027, "
    "because agents optimize what users click, while humans notice what "
    "users are too embarrassed to request."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
