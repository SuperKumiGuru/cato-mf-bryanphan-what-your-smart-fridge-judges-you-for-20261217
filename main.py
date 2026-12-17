# Entry: smart fridge message about fourth 2 AM door opening as a deadpan group chat line

"""Write a smart-fridge family-group-chat message to /output/entry.txt."""

import os


def main():
    # Criteria: hits premise (4th time, 2 AM), punchline lands in final words,
    # relatable late-night detail, original framing.
    line = "Four times at 2 AM to this fridge — honestly the cold aisle feels more like home than your kitchen"

    out_dir = os.environ.get("MF_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
