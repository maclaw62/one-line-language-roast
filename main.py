"""Write the entry's one-line language roast."""

import os

line = (
    "English is three languages in a trench coat, mugging other "
    "tongues for vocabulary, then mispronouncing half the loot."
)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
