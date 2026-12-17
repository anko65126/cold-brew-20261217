"""Cold brew concentrate recipe entry."""

import os

PARTS = [
    "100g coarse coffee + 800g cold water in a jar;",
    "stir once, steep 16h chilled.",
    "Paper-filter, never squeeze the grounds.",
    "Dilute 1:1 with water or milk: no squeeze, no bitterness.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(" ".join(PARTS))


if __name__ == "__main__":
    main()
