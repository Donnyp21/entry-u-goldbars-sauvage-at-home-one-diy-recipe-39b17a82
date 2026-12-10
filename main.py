#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes one short DIY recipe (<=1000 chars) to /output/entry.txt.
Draft: blind-pairwise winner (variant E) — per-note drops + ml, base-first
mixing order, 4-week maceration bloom, full safety, sensory payoff line.
"""

import os

ENTRY = (
    "Sauvage at Home \u2014 fresh-spicy EDP, 20%. Makes 30ml. Concentrate, 120 drops = 6ml: "
    "top 40 drops (2ml) Calabrian bergamot; heart 24 drops (1.2ml) lavender, "
    "16 drops (0.8ml) Sichuan pepper, 8 drops (0.4ml) star anise; base "
    "16 drops (0.8ml) ambroxan, 16 drops (0.8ml) vanilla. 1. Add base oils "
    "first, then heart, then top, swirling 10 seconds between each. 2. Add "
    "24ml perfumer's alcohol, cap and shake 10 seconds. 3. Rest 4 weeks in a "
    "cool dark place for the maceration bloom \u2014 the pepper softens into "
    "the lavender and the ambroxan rounds the vanilla \u2014 shaking once a "
    "week. 4. Strain through a coffee filter if cloudy and decant into a "
    "spray bottle. Patch-test one drop on your inner arm and wait 24 hours. "
    "Alcohol is flammable: keep away from flames and mix by an open window. "
    "Store in dark glass, cool, away from heat. It opens bright bergamot, "
    "warms to peppery lavender, and dries down to smooth ambroxan-vanilla "
    "that lasts all day."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
