import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

sentence = "I saw you wave, I just assumed it was for the bus behind me, and now that I've checked my wing mirror there isn't one — so, yeah, my bad, I owe you a stop."

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(sentence)