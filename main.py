"""One Packet, One Genius Upgrade entry, v2: miso butter cluster."""

import os

ENTRY = (
    "Whisk a knob of butter and a teaspoon of white miso into the hot broth "
    "off the heat, turning thin packet soup silky, savoury and faintly "
    "sweet, like a tonkotsu shortcut."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
