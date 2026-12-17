import os

ENTRY = (
    "1. Off the heat now; set the pot in shallow cold water, lid on, rest 5 minutes.\n"
    "2. Spoon the pale rice into a bowl, stopping well above the dark crust; never scrape.\n"
    "3. Fluff with a fork, lay a slice of bread on top, cover 5 minutes; discard the bread."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
