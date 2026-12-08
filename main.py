"""One Packet, One Genius Upgrade.

Writes a single vivid sentence to /output/entry.txt naming the one
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The upgrade: a pinch of baking soda in the boiling water. The alkaline
bath gives the noodles a springy, ramen-shop chew instead of the usual
limp softness, and the broth turns glossier and deeper while the steam
smells like a late-night noodle bar.
"""

import os

ENTRY = (
    "A pinch of baking soda in the boiling water turns limp instant "
    "noodles springy and ramen-shop chewy, the broth turning glossy "
    "and deep as steam smells of a late-night noodle bar."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
