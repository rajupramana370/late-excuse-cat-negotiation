"""Write a one-line late excuse to /output/entry.txt."""

import os

LINE = "Sorry I'm late — my cat held my keys hostage until I agreed to her terms."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 characters, got {len(LINE)}"
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
