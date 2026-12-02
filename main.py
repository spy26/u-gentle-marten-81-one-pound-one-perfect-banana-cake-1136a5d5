#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun slot 31.

Writes the final V2 recipe text (949 characters, ASCII) to
$MAKEFUN_OUTPUT_DIR/entry.txt, mode 0644.

Stdlib only. No network, no randomness, no clock. Deterministic:
every run writes byte-identical output.
"""

import os
import stat

# Recipe built from named sections, joined with single spaces, so the
# structure (scene / ingredients / method / variations / tips) stays
# visible in the code while the output is one fixed paragraph.
_SCENE = (
    "At 5 a.m. in Marco's bakery on Dock Street, the first cake goes in "
    "before the shutters rise, and the whole street smells of it by six."
)
_INGREDIENTS = (
    "Flour 1 lb (454 g), butter 1 lb (454 g), sugar 1 lb (454 g), eggs "
    "1 lb (454 g, about 9), very ripe bananas 1 lb (454 g peeled, about 4), "
    "black-spotted and soft."
)
_METHOD = (
    "Heat the oven to 180C (350F); butter and line a loaf tin. "
    "Cream butter and sugar 5 minutes until pale and fluffy. "
    "Beat in the eggs one at a time. "
    "Mash the bananas with a fork and stir them in. "
    "Fold in the flour in two batches, just until the streaks vanish. "
    "Bake 60-70 minutes, until a skewer comes out clean and the top "
    "springs back. Cool 15 minutes in the tin, then turn out."
)
_VARIATIONS = (
    "Variations: fold in 100 g toasted walnuts, or add the zest of one "
    "lemon for a brighter crumb."
)
_TIPS = (
    "Tips: weigh the bananas peeled, or the crumb turns wet; stop folding "
    "the moment the flour disappears, or it rises then sinks; use bananas "
    "with black skins, or the flavour stays shy."
)

SECTIONS = (_SCENE, _INGREDIENTS, _METHOD, _VARIATIONS, _TIPS)
RECIPE = " ".join(SECTIONS)

EXPECTED_CHARS = 949
GATE_MIN, GATE_MAX = 1, 1000


def _validate(text: str) -> None:
    """Guard the competition gate before writing anything."""
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise ValueError(
            f"recipe is {len(text)} chars, outside gate {GATE_MIN}-{GATE_MAX}"
        )
    if len(text) != EXPECTED_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, expected {EXPECTED_CHARS}")
    if not text.strip():
        raise ValueError("recipe is blank")
    text.encode("ascii")  # raises UnicodeEncodeError on any non-ASCII char


def _write_entry(path: str, text: str) -> None:
    """Write text as UTF-8 (no newline translation), mode 0644."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        handle = os.fdopen(fd, "w", encoding="utf-8", newline="")
    except BaseException:
        os.close(fd)
        raise
    with handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    _validate(RECIPE)
    try:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    except KeyError as exc:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set") from exc
    os.makedirs(out_dir, exist_ok=True)
    _write_entry(os.path.join(out_dir, "entry.txt"), RECIPE)


if __name__ == "__main__":
    main()
