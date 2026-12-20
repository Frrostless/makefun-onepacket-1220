"""One Packet, One Genius Upgrade entry, v5 champion: chili crisp peanut sauce."""

import os

ENTRY = (
    "Toss drained noodles through 1 tablespoon each of peanut butter and "
    "chili crisp loosened with 2 tablespoons of hot noodle water and black "
    "vinegar until glossy, nutty and tingling."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
