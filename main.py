"""One Packet, One Genius Upgrade entry, v4: scallion oil technique cluster."""

import os

ENTRY = (
    "Pour 2 tablespoons of smoking-hot oil over scallions, garlic and the "
    "seasoning packet in your bowl, then add noodles and broth for an "
    "instant fragrant scallion oil."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
