import os

# The laptop spends its last 1% of battery on this very sentence.
LINE = "I have 1% left and I'm spending it on this sentence, not your spreadsheet."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
