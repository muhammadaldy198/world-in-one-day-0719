#!/usr/bin/env python3
"""Copy the broadsheet image to the output directory."""
import os
import shutil

# Saturday, 5 December 2026: every story date-checked, event vs report.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()
