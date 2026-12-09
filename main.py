"""Writes one commit message to /output/entry.txt (deterministic, stdlib only)."""
import os

LINE = "small refactor: renamed one variable; 214 files disagreed and have been corrected"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
