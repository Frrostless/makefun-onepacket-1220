"""One Packet, One Genius Upgrade entry, v3: kimchi cheese cluster."""

import os

ENTRY = (
    "Stir chopped kimchi and a slice of American cheese into the boiling "
    "noodles for 30 seconds, so the broth turns tangy, spicy and creamy, "
    "clinging to each strand."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
