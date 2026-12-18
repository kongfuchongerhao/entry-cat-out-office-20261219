import os

LINE = (
    "Auto-reply: my human is on vacation and I have promoted myself to "
    "management; your email will be reviewed after my nap, and urgent "
    "matters should be slid under the door with treats."
)

# MAKEFUN_OUTPUT_DIR lets local runs redirect the entry file.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
