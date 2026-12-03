#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — writes the one-line excuse to /output/entry.txt.

Entry D3, v2 champion: a revolving door stops halfway and holds the narrator
hostage between lobby and street until security talks it down. It beat the
live v1 (funeral procession for a traffic light) 2-0 under the actual judge
model (GLM) in both orders, and beat the runner-up L1 (raccoon auditing the
trash) 2-0 under GLM as well. Straight-face premise the field is unlikely
to use: a door as hostage-taker, security as negotiator.

Gate record (blind pairwise, both orders, margins in parentheses): D3
beat the live v1 (funeral procession for a traffic light) under GLM 2-0
(margins 3,3) and beat runner-up L1 (raccoon auditing the trash) under
GLM 2-0 (margins 2,3). Nemotron split 1-1 on both matchups (3,3 vs v1;
2,3 vs L1), so GLM — the actual judge model — was unanimous for D3 in
every comparison while Nemotron deadlocked. Entry is 118 bytes, one line.
"""
import os

ENTRY = "The revolving door stopped halfway and held me hostage between the lobby and the street until security talked it down."

def main():
    # One line, no newline inside: the gate counts every byte, and a stray
    # newline would both waste a character and break the "one line" brief.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY.encode("utf-8")) <= 159, f"entry is {len(ENTRY.encode('utf-8'))} bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
