"""Out of Office, Out of Patience — one line from a snapped AI assistant."""

import os

LINE = "Thank you for your email. I am currently out of the office, still on prompt 10,000, which asked for this reply as a haiku, a sonnet, and a PDF."


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
