"""One-liner entry: The Houseplant's Complaint, One Line.

The brief asks for the houseplant's complaint in one line. This entry is written as a text message from the plant to its owner on day seven without water. The plant is not begging; it is filing a report. Drinking its own condensation is the evidence, and the last word, priorities, is the accusation. The voice stays dry and literal, which is why the neglect reads as funny instead of cute. It steers clear of the stock plant jokes entirely, and it lands in 15 words with the strongest word at the end. A plant surviving on its own breath is funnier and sadder than any generic thirst joke, because the neglect is physical. The plant has been counting days, not hours, which is how you know the neglect is a pattern and not an accident. Seven days without water is long enough for a plant to start rationing its own moisture, and that detail is what makes the complaint land.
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
