import os
from pathlib import Path


ENTRY = "Toast soft sesame bun; sear thin 1/10-lb beef patty 2 min/side, salt, melt American cheese; add 2 pickles, diced onion, 1 tsp ketchup/mustard; wrap 1 min."
assert 1 <= len(ENTRY) <= 160

output_path = Path(os.environ.get("ENTRY_TXT", "/output/entry.txt"))
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(ENTRY + "\n", encoding="utf-8")
