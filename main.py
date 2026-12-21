"""One Packet, One Genius Upgrade entry, v6 challenger: brick-red tomato-butter noodles.

Orthogonal to the crowded miso / chili crisp / carbonara / peanut satay
clusters and to v1-v5: the genius move is a technique, frying tomato paste
in butter until brick-red so it turns jammy and deeply savory.
"""

import os

ENTRY = (
    "Fry 2 tablespoons tomato paste in 1 tablespoon butter until brick-red, "
    "whisk in seasoning and 1/4 cup noodle water, then toss noodles until "
    "glossy, jammy and deeply savory."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
