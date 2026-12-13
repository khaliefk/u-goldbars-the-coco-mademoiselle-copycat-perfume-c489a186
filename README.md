# The Coco Mademoiselle Copycat Perfume Recipe Contest

[![make.fun](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/khaliefk/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/khaliefk/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

A short DIY perfume recipe for the make.fun bounty "The Coco Mademoiselle
Copycat Perfume Recipe Contest". The blend follows the original's public
notes: Sicilian orange and bergamot on top, May rose, jasmine and lychee in
the heart, then patchouli, vetiver, vanilla and white musk underneath. It
is an original inspired-by recipe. Nobody here has Chanel's formula.

## Run

```sh
python3 main.py
```

Stdlib only, no network. The program checks the entry against the house
gate (UTF-8 text, 1 to 800 characters) and writes it to
`/output/entry.txt`. On a local machine where `/output` is not writable, it
falls back to `./entry.txt`.

## Entry

> Weekend Coco Mademoiselle (inspired-by, not Chanel's formula): 30ml spray, ~10% EDT, 10 minutes.
> Need: 30ml glass spray bottle, dropper, 27ml perfumer's alcohol (or 190-proof vodka), skin-safe oils (fragrance oils for lychee, white musk, vanilla).
> 60 drops total (~3ml). Base: white musk 10, patchouli 8, vanilla 6, vetiver 3. Heart: May rose 8, jasmine 7, lychee 4. Top: bergamot FCF 8, Sicilian orange 6.
> 1. Base first: musk+vanilla coat the patchouli so it dries clean and powdery, not earthy. Signature trick.
> 2. Add heart, then citrus; swirl 10 seconds.
> 3. Top up with alcohol, cap, shake 30 seconds.
> 4. Rest dark 24-48h, shake once. Spray pulse points.
> Patch-test inner elbow; stay within supplier IFRA limits; bergamot must be FCF.
> Too earthy? Next batch: patchouli 6, musk 12.

## Why it is built this way

Drops, because a beginner owns a dropper and probably not a graduated
cylinder. Sixty drops is roughly 3 ml of oils in 27 ml of alcohol, so the
finished 30 ml spray lands near 10% EDT strength. The base goes into the
bottle first. Musk and vanilla coat the patchouli before anything else
touches it, which keeps the drydown clean and powdery instead of earthy,
and the rest is short, 24 to 48 hours in the dark. Bergamot is specified
FCF (furanocoumarin-free), and the recipe closes with a patch test and the
supplier's IFRA limits.
