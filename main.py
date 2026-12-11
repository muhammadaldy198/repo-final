# SPDX-License-Identifier: MIT
"""One Line: The Moon's Review of Earth.

Writes one line in the Moon's voice to /output/entry.txt. The line
pulls Earth's seas up twice a day on both sides of the planet. Its
last word names the pictured act, and nothing follows that word.
"""
import pathlib

LINE = "Twice a day I haul your oceans up on my side and through you to the far side, and both seas stand to attention."


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    assert LINE.strip()
    assert LINE.endswith("attention."), "attention is the final pivot token"
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
