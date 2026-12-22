import os

TEXT = (
    "Santal 33-inspired kitchen perfume (100 g, original blend, not Le Labo's formula). "
    "Weigh on a 0.01 g scale: perfumer's alcohol 78.5 g; sandalwood oil 6.0; "
    "cedarwood oil 4.0; ambroxan 10% dilution 4.0; orris/iris butter 2.0; "
    "cosmetic-grade leather accord 2.0; cardamom oil 1.5; papyrus oil 1.5; "
    "violet leaf absolute 10% dilution 0.5. Total 100.0 g. "
    "Put the alcohol in a clean amber glass bottle. Stir in the ambroxan dilution "
    "and iris until dissolved, then sandalwood, cedar, papyrus and leather; "
    "add violet and cardamom last. Cap, label with the date, and macerate 21 days "
    "cool and dark, shaking gently daily in week 1. Chill 24 hours, coffee-filter "
    "into a spray bottle, then rest 7 more days. "
    "Safety: cosmetic-grade materials only, follow supplier limits, keep away from "
    "flames, eyes and broken skin. Patch-test inside the elbow for 24 hours; "
    "stop if itching, burning or redness appears."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
