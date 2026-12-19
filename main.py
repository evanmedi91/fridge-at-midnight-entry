# Writes the one-line joke about the midnight fridge to entry.txt.
# One sentence, well under the 280-character gate.
import os

ENTRY = (
    "At midnight I open the fridge like it owes me answers, and it only "
    "ever replies in cold pizza and yesterday's regrets."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
