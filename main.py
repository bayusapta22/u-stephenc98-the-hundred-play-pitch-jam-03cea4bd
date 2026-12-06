"""Ghostlight Grocer — entry for The Hundred-Play Pitch Jam.

Writes a four-line pitch for an original game to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Python 3 standard library only. No network access. Deterministic:
the same bytes are written on every run.
"""

import os

PITCH = (
    "Ghostlight Grocer\n"
    "You run the only corner shop ghosts can enter, and every customer "
    "pays in the one thing they never got to say.\n"
    "The bell rings and a ghost in a wedding dress drifts in, fading "
    "fast, so you race her outline to the right shelf \u2014 bottled "
    "apologies, spare keys, unsent letters \u2014 and press the words "
    "she forgot into her hands before she vanishes.\n"
    "Each night the shop restocks from a new decade \u2014 1920s bottled "
    "apologies, 1980s spare keys, 2020s unsent texts \u2014 so no shelf, "
    "ghost or list ever repeats, and regulars remember what you sold "
    "them and return with the next thing they left unsaid."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
