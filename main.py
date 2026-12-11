import os
from pathlib import Path

ENTRY = """Ruby Air \u2014 inspired-by home spray (original, from public notes only), 30ml at 20%.
Concentrate 6.0ml (perfumery suppliers; 10% solutions in DPG/alcohol unless neat): ambroxan 10% 2.40ml (ambergris glow), Iso E Super 0.45 (amberwood), ethyl maltol 10% 1.20 (sugar-cane caramel), jasmine absolute 10% 0.60, saffron absolute 10% 0.30, fir balsam absolute 0.45, Virginia cedarwood 0.45, oakmoss absolute 10% 0.15.
Measure by syringe into amber glass: oakmoss, fir (warm in hand), cedar, Iso E; stir in ambroxan + ethyl maltol until clear; jasmine, saffron last. Cap, rest 48h. Add perfumer's alcohol to 30.0ml total (about 24ml), shake.
Macerate dark/cool 3-4 weeks, shake daily week 1; settled when saffron's medicinal edge softens into sweet amber. Chill 2h, coffee-filter only if cloudy.
Wear: patch-test first (oakmoss/jasmine allergens; avoid broken skin), 1-2 sprays pulse points, don't rub. Store capped, cool, dark; use within 12 months."""

def validate(text):
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("entry must be 1-1000 non-empty characters")
    amounts = [2.40, 0.45, 1.20, 0.60, 0.30, 0.45, 0.45, 0.15]
    if abs(sum(amounts) - 6.0) > 1e-9:
        raise ValueError("concentrate amounts must total 6.0ml")
    return text

def main():
    validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
