"""Balanced brackets checker - make.fun entry."""
import os
from pathlib import Path


PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(line):
    """True when every bracket closes in reverse order; other chars ignored."""
    pairs = PAIRS
    stack = []
    for char in line:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    return not stack


def main():
    input_dir = Path(os.environ.get("INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    input_path = next(input_dir.glob("*.in"))
    text = input_path.read_text(encoding="utf-8")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    results = ["true" if is_balanced(line) else "false" for line in lines]
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / (input_path.stem + ".out")).write_text(
        "\n".join(results) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
