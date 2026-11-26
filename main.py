#!/usr/bin/env python3
"""Entry for make.fun: Alien Field Notes, The Two Day Earth Review.

The entry is one line of at most 200 characters: a review of
planet Earth written by an alien tourist and left behind in
the visitor log. The review follows the format any honest
travel review follows, stars first and one specific complaint
after, because a review with no complaint is an advertisement.
The complaint chosen is the most Earth thing observable from
orbit: a species that owns a beautiful planet, then pays good
money to sit motionless in metal boxes beneath its scenery,
honking at the sky as if the sky had cut them off.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "★★★★ — Stunning planet; the locals pay to sit in traffic "
    "beneath the scenery and honk at the sky for weather they "
    "ordered online."
)

# Field note: no other species in the survey charges itself
# rent to admire its own atmosphere from a stationary box
# with the windows up and the engine running, for ambience.
STARS_AWARDED = 4


def render_entry() -> str:
    """Return the review exactly as the alien filed it."""
    return ENTRY_TEXT


def fits_one_field_note(text: str) -> bool:
    """Confirm the note is a single line under 200 characters."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert fits_one_field_note(text), "field notes stay under the cap"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
