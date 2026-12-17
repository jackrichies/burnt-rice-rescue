# SPDX-License-Identifier: MIT
import os

ENTRY = (
    "1. Off the heat, lid on, never stir: scraping sends bitter smoke through clean rice.\n"
    "2. Spoon the pale top into a warm bowl, stopping a finger above the crust; no water, stay fluffy.\n"
    "3. Lay white bread on top, damp towel over, 5 minutes, then remove: it drinks the burnt smell."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
