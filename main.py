"""Save the Burnt Rice: write the frozen three-step rescue entry.

The entry text below is the tournament winner, kept byte-identical;
this module only handles writing it to the required output path.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = '1) Kill the heat; lift the pale top in shallow sections to a bowl, sacrificing 2 cm above the crust, never stirring. 2) Spread thin, rest uncovered 3 minutes: steam and burnt smell leave. 3) Discard dark flecks, fluff gently, cover warm.'


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
