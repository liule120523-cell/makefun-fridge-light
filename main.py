"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line, at most 160 characters, to entry.txt in the output
directory: the fridge light's deadpan report of a 3 a.m. leftover.

Craft, from this bounty's judge brief (fridge-light voice first, then a
concretely named leftover, an excuse mumbled mid-bite, a person or pet
blamed at breakfast, and a final clause that turns the line) and the
pattern of similar finished one-line bounties (a personified object
confessing specific details -- an exact time, a labeled container --
before a twist ending): the leftover is the roommate's labeled pad
thai eaten cold, the excuse is the late rent, and the blame lands on
the goldfish, the one suspect in the kitchen who could not possibly
have done it. An earlier draft blaming the cat was dropped because a
cat near an open fridge is plausible; a goldfish is not, and that gap
is the joke. The closing turn reframes the light itself: it does not
just shine on the scene, it informs on it.
"""

import os
from pathlib import Path

MAX_CHARS = 160

LINE = (
    "3:07 a.m.: she's eating her roommate's labeled pad thai cold "
    "— 'rent was late anyway' — and the goldfish gets blamed at "
    "breakfast. I glow, therefore I snitch."
)


def validate(line: str) -> str:
    """Return the line unchanged, or fail before anything is written."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1 to 160 characters")
    if "\n" in line:
        raise ValueError("line must be one line")
    # The light speaks at a specific minute past 3 a.m.
    if not line.startswith("3:07 a.m.:"):
        raise ValueError("line must open at 3:07 a.m.")
    # The leftover is named concretely, label and all.
    if "roommate's labeled pad thai cold" not in line:
        raise ValueError("line must name the labeled pad thai")
    # The excuse is mumbled mid-bite, in her own words, set off by the
    # two em dashes that pace the line: scene, excuse, blame, turn.
    if "'rent was late anyway'" not in line:
        raise ValueError("line must keep the rent excuse")
    if line.count("—") != 2:
        raise ValueError("line must keep both em dashes")
    # Breakfast blame lands on the one impossible suspect.
    if "goldfish gets blamed at breakfast" not in line:
        raise ValueError("line must blame the goldfish at breakfast")
    # The final clause turns the light from witness to informant.
    if not line.endswith("I glow, therefore I snitch."):
        raise ValueError("line must end on the snitch turn")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
