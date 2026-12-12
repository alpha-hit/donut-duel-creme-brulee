#!/usr/bin/env python3
"""Donut Duel final-round entry: Creme Brulee Custard Donuts.

WIN METHOD - 3 original candidates drafted in-session for the final:
A CHOSEN creme brulee custard donuts: both earlier entries were glazed
  rings (brown-butter pecan, then pandan-coconut) and both landed
  mid-field, so the final changes shape AND technique - pillowy filled
  rounds, a vanilla custard centre, and a crackly torched sugar shell
  the eater taps through like the classic dessert. Vanilla does two
  jobs (dough and custard), ratios stay textbook (~65% hydration,
  1.7% yeast, 1.7% salt, 175C fry), and every step has grams, minutes
  or a temperature a beginner can follow.
B REJECTED miso-honey sesame ring: salty-sweet is fresh, but it is
  still a glazed ring - the exact silhouette the judge has already
  scored twice for us and hundreds of times across the field.
C REJECTED apple-cider cinnamon cake donut: reduced cider in dough and
  glaze is a neat two-job trick, but cake crumb dries within hours and
  a 15-minute reduction plus a seasonal flavour narrows its appeal.
Only the sharpest candidate (A) is submitted.
"""
import os
import sys

ENTRY = (
    "Creme Brulee Custard Donuts (makes 8)\n"
    "Dough: 300g plain flour, 40g caster sugar, 5g instant yeast "
    "(1 1/2 tsp), 5g fine salt (1 tsp), 150ml warm milk (38C), 1 egg, "
    "30g melted butter, 5ml vanilla. Knead 8 min until smooth, rise "
    "60 min until doubled. Divide into 8 balls (about 70g each), rest "
    "20 min on floured paper squares.\n"
    "Custard: whisk 3 egg yolks, 50g caster sugar, 25g cornflour and a "
    "pinch of salt; pour over 250ml hot milk with 5ml vanilla, cook "
    "2 min whisking until thick enough to hold a line, chill 30 min.\n"
    "Fry balls in oil at 175C, 90 sec a side until deep gold; drain "
    "2 min. Poke a hole in each side with a chopstick, pipe or spoon "
    "in about 30g custard until heavy (a zip bag with the corner "
    "snipped works as a piping bag). Sprinkle 1 tsp caster sugar "
    "over each top and torch 20 sec (or grill 2 min) until amber; "
    "rest 2 min, then tap the crackly shell and eat warm."
)


def validate(text):
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")  # must be valid UTF-8
    for beat in ("300g", "60 min", "175C", "Custard:", "torch", "crackly"):
        if beat not in text:
            raise ValueError(f"missing required beat: {beat}")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
        with open(path, encoding="utf-8") as fh:
            if fh.read() != ENTRY + "\n":
                raise ValueError("read-back round-trip mismatch")
    print(ENTRY)


if __name__ == "__main__":
    sys.exit(main())
