"""make.fun contest entry: smoke detector restaurant review."""

import os

MESSAGE = "2/5: Seated above party table; service heard my chirp and took a bow, mistaking it for applause. I need a battery, not an encore."

def main():
    assert len(MESSAGE) <= 180, f"MESSAGE too long: {len(MESSAGE)} chars"
    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as f:
            f.write(MESSAGE)


if __name__ == "__main__":
    main()