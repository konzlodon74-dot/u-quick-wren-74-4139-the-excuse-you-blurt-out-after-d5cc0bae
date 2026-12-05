#!/usr/bin/env python3
"""Writes the one-liner excuse to /output/entry.txt."""
import os

LINE = "THAT WAS SUPPOSED TO BE STAGING! Quick, blame the migration — nobody check if the backups work!"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
