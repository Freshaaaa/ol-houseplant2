"""One-liner entry: The Houseplant's Complaint, One Line.

The brief asks for the houseplant's complaint in one line. This one is written as a text message from the plant to its owner on day seven without water. The plant is not begging; it is filing a report. Drinking its own condensation is the evidence, and the last word, priorities, is the accusation.
"""
import os

LINE = "Day seven. I've started drinking my own condensation. We need to talk about your priorities."

assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside gate 1..140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
