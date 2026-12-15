import os

RECIPE = """Sweet Iris — inspired-by La Vie Est Belle, from public notes only: an original blend, not the proprietary formula. 30.0g, 20% strength.
Grams: perfumer's alcohol 24.0. Top: blackcurrant 0.6, pear 0.8. Heart: iris 1.0, jasmine 0.7, orange blossom 0.5. Base: praline 0.9, vanilla 0.7, patchouli 0.4, tonka bean 0.4. Total 30.0g (6.0+24.0).
Iris leads the heart, praline the base; low patchouli grounds without earthiness.
1) Weigh base, heart, top into a clean glass bottle, swirling each layer. 2) Add alcohol slowly, cap, shake 30s. 3) Macerate sealed, dark, 14 days, shaking every other day. 4) Chill overnight, coffee-filter if cloudy, bottle.
Safety: patch-test a drop on your inner elbow, wait 24 hours; redness or itching means don't wear it. Keep off broken skin, away from eyes."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
