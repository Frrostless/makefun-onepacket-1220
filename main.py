"""One Packet, One Genius Upgrade entry, v1: jammy egg cluster."""

import os

ENTRY = (
    "Crack an egg into the simmering broth for the last 90 seconds and break "
    "the jammy yolk over the noodles, so it melts into the soup as a rich, "
    "golden sauce that coats every bite."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
