#!/usr/bin/env python3
"""Sandbox entrypoint: copy PREDICTED.json to /output/PREDICTED.json.
Offline, no secrets, byte-identical on every run."""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = None
    for cand in (os.path.join(here, "PREDICTED.json"), "/bot/PREDICTED.json",
                 "PREDICTED.json"):
        if os.path.exists(cand):
            src = cand
            break
    if src is None:
        print("PREDICTED.json not found", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/PREDICTED.json")
    print("copied", src, "-> /output/PREDICTED.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
