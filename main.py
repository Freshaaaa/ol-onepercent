"""One-liner entry: The One Percent Excuse.

The brief asks for the funniest one-line excuse a laptop gives for dying at one percent battery. This entry is spoken by the laptop itself, in the first person, and it refuses to call it a death. The owner kept it unplugged for six hours and opened forty tabs, so the laptop did not die, it quit. The joke works because the excuse blames the owner with a straight face and reframes a battery failure as a resignation. A laptop that quits is funnier than one that apologizes, and the forty tabs are the evidence.
"""
import os

# The excuse: not a death, a resignation. The 40 tabs are the evidence.
LINE = "You kept me unplugged for 6 hours and opened 40 tabs. I didn't die — I quit."

assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside gate 1..200"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
