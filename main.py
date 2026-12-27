"""Smoke Detector Restaurant Review — make.fun entry.

Writes one line (1-180 characters) to entry.txt in the output directory:
a zero-star restaurant review of a burnt chicken dinner, written by the
kitchen smoke detector that watched it happen.
"""
import os

LINE = (
    "Zero stars for the chicken, five for the smoke. The chicken was charcoal by 6:45, "
    "the pan was a campfire, and the neighbors called to ask how the review ended."
)

CAP = 180
assert 1 <= len(LINE) <= CAP, len(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8", newline="") as fh:
    fh.write(LINE)

written = open(out_path, encoding="utf-8").read()
assert written == LINE and 1 <= len(written) <= CAP
print(f"wrote {out_path} ({len(written)} chars)")
