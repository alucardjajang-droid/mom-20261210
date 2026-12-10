# SPDX-License-Identifier: MIT
"""Entry 123: Your Mom's Most Repeated Line.

Writes one line: the sentence mom repeats most often, in her own voice.
"""
import os

LINE = "Setiap jam 12 siang Mama WA 'SUDAH MAKAN???', tiga tanda tanya, seolah selama 25 tahun aku belum juga belajar makan sendiri."


def main():
    # Gate requires exactly the line, no trailing newline.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    if not out_dir or not os.path.isdir(out_dir):
        out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(
            os.path.abspath(__file__)
        )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
