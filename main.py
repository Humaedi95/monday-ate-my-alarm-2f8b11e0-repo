"""Monday Ate My Alarm: one funny excuse line.

Writes a single excuse (<= 160 characters) to /output/entry.txt,
as the competition gate requires.
"""

import os

# The alarm did ring -- just inside a dream, where I could politely
# thank it and roll over. Specific time, one sock, misplaced
# confidence: a small disaster, entirely the alarm clock's fault.
EXCUSE = (
    "Sorry, my alarm rang inside a dream, I politely thanked it and "
    "rolled over, then woke at 9:40 wearing one sock and full confidence."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
    except OSError:
        # Local fallback when /output is not writable (e.g. testing
        # on a laptop): write beside this file instead.
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
        print(f"Wrote {len(EXCUSE)} characters to {fallback}")
        return
    print(f"Wrote {len(EXCUSE)} characters to {output_path}")


if __name__ == "__main__":
    main()
