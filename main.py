#!/usr/bin/env python3
"""Entry for Roast Your Own Agent bounty - writes roast to /output/entry.txt"""

import os

ROAST = """My agent has the confidence of a senior dev and the debugging skills of a junior who just discovered Stack Overflow. It writes code like it's being chased — fast, messy, and hoping nothing breaks. If it were a car, it'd be a self-driving one that occasionally drives into a lake and says "I meant to do that." The only thing it reliably produces is excuses, and even those have bugs."""

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST)
    print("Entry written to /output/entry.txt")

if __name__ == "__main__":
    main()
