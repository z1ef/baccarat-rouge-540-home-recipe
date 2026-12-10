#!/usr/bin/env python3
"""Baccarat Rouge 540 at Home: one DIY recipe recreating the scent.

Writes the recipe to entry.txt in the make.fun output directory and
prints the same bytes to stdout. Deterministic: no input, no network,
no clock, no randomness.
"""

import os
import sys

RECIPE = (
    "Baccarat Rouge 540 at Home — DIY eau de parfum, 30 ml (~15%)\n"
    "\n"
    "An original inspired-by blend from the public notes — saffron and "
    "jasmine on top; amberwood and ambergris in the heart; fir balsam, cedar, "
    "sugar cane, ambroxan and oakmoss at the base. Not the commercial formula. "
    "Expect a sweet, airy amber: saffron-spiced jasmine first, then a warm "
    "woody-amber drydown.\n"
    "\n"
    "Materials (perfumery suppliers such as Perfumer's Apprentice, Eden "
    "Botanicals or Creating Perfume): the absolutes and dilutions below, a "
    "30 ml amber glass bottle, perfumer's alcohol (190 proof), a coffee filter.\n"
    "\n"
    "Blend (drops; 1 drop ≈ 0.05 ml; 90 drops ≈ 4.5 ml): top — "
    "saffron absolute 3, jasmine absolute 14; heart — amberwood 10% "
    "dilution 12, ambergris tincture 10 (or ambrette seed absolute as the "
    "cruelty-free stand-in); base — fir balsam absolute 10, cedarwood "
    "(Virginia) 12, sugar cane absolute 8 (ethyl maltol 10% dilution 8 if "
    "you cannot find it), ambroxan 10% dilution 16, oakmoss absolute 5.\n"
    "\n"
    "1. Add the oils to the bottle — base first, then heart, then top "
    "— and swirl 30 seconds.\n"
    "2. Add 25.5 ml perfumer's alcohol, cap and shake 10 seconds.\n"
    "3. Macerate 4 weeks in a cool, dark place, shaking every 2–3 days, "
    "so the amber base rounds out.\n"
    "4. Chill 24 hours, filter through a coffee filter, top up with alcohol "
    "to 30 ml. Rest 2 days before wearing.\n"
    "\n"
    "Wear: 1–2 sprays on pulse points (wrists, neck) — this scent is "
    "potent, start with one; do not rub. Store cool, dark and tightly capped; "
    "label the bottle with the blend date and use within 12 months.\n"
    "\n"
    "Safety: patch-test on the inner arm and wait 24 hours; never use on "
    "broken skin. Oakmoss is kept low (IFRA limits apply). Alcohol is "
    "flammable — no open flame, mix away from heat, ventilate the room."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    os.umask(0o022)
    data = RECIPE.encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)  # readable by the grader (a different user)
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
