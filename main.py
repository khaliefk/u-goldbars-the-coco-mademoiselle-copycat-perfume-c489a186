#!/usr/bin/env python3
"""Emit the Coco Mademoiselle inspired-by perfume recipe entry.

Standard library only. The entry is validated against the house gate
(UTF-8 text, 1 to 800 characters, not only whitespace) and written to
/output/entry.txt, falling back to ./entry.txt when /output is not
writable (local runs).
"""
from pathlib import Path

ENTRY = """Weekend Coco Mademoiselle (inspired-by, not Chanel's formula): 30ml spray, ~10% EDT, 10 minutes.
Need: 30ml glass spray bottle, dropper, 27ml perfumer's alcohol (or 190-proof vodka), skin-safe oils (fragrance oils for lychee, white musk, vanilla).
60 drops total (~3ml). Base: white musk 10, patchouli 8, vanilla 6, vetiver 3. Heart: May rose 8, jasmine 7, lychee 4. Top: bergamot FCF 8, Sicilian orange 6.
1. Base first: musk+vanilla coat the patchouli so it dries clean and powdery, not earthy. Signature trick.
2. Add heart, then citrus; swirl 10 seconds.
3. Top up with alcohol, cap, shake 30 seconds.
4. Rest dark 24-48h, shake once. Spray pulse points.
Patch-test inner elbow; stay within supplier IFRA limits; bergamot must be FCF.
Too earthy? Next batch: patchouli 6, musk 12."""


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} characters, cap is 800")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    data = text.encode("utf-8")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
    except OSError:
        Path("entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
