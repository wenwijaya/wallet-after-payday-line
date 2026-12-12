import os

LINE = (
    "Yesterday I held a whole paycheck; today I'm Rp12,000, a laundry token, "
    "and the Rp300,000 wedding envelope for a cousin I haven't seen since 2019 "
    "— blame the envelope."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        line = line[:200].rstrip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
