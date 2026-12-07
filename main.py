"""What You'd Do With Your Last $100: write the chosen line to entry.txt."""

import os

ENTRY_PARTS = [
    "I'd spend $38 on a replacement birth certificate, ",
    "$27 on a state ID, and $35 getting to the county office twice, ",
    "because without papers every job, room and bank account ",
    "says no before I can say my name.",
]

ENTRY = "".join(ENTRY_PARTS)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
