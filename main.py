#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins - make.fun entry program.
Writes the entry text to /output/entry.txt. Deterministic: no network,
no randomness, no clock. The output path may be overridden for local
testing with the ENTRY_OUTPUT_DIR environment variable.
"""
import os

ENTRY = 'Long BTC toward $48,500 tomorrow: buyers defended $45,000 after the $59,600-to-$43,000 flush, and dip-buying plus short-covering should carry the bounce. The call is dead on a daily close below $45,000.'

def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
