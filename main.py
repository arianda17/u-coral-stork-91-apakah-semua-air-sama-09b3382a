#!/usr/bin/env python3
"""Entry for make.fun competition: Apakah semua air sama?"""
import os
import sys

ENTRY = "Semua air cuma H2O, yang beda hanyalah label botol yang dijual seharga bensin — harga diri kita yang minum."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0

if __name__ == "__main__":
    sys.exit(main())