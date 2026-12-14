"""Write one home recipe line to /output/entry.txt."""

import os

LINE = (
    "Grandma's beef rendang tastes like home because she toasts grated "
    "coconut till it smells of caramel and smoke, then lets the sauce "
    "catch on the pan once — we fight over those dark, sticky bits."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200  # the gate: 1 to 200 characters
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
