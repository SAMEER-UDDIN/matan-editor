"""Print word timings in a source-time range, to plan an edit.

Usage: python scripts/words.py raw/video.words.json START END
"""
import json
import sys

words = json.load(open(sys.argv[1], encoding="utf-8"))
a, b = float(sys.argv[2]), float(sys.argv[3])
print(" ".join(f"{w['s']:.2f}-{w['e']:.2f}:{w['w']}" for w in words if a <= w["s"] <= b))
