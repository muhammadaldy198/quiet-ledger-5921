"""An empty desk mug texts its owner at 3 PM, begging for a refill."""

import os

TEXT = (
    "3 PM, empty since 11:40: on your 2:47 client call, "
    "they asked if we were closing. Refill me, solvent."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    assert "\n" not in TEXT
    assert "3 PM" in TEXT and "empty" in TEXT and "Refill" in TEXT
    assert "11:40" in TEXT and "2:47" in TEXT and TEXT.endswith("solvent.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
