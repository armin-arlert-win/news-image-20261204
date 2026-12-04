"""Verify entry.png for the news-image edition of 4 Dec 2026.

Checks, all of which must pass before the entry is submitted:
  1. entry.png is a whole PNG, 1024x1024, at most 1 MiB.
  2. Stories are numbered 1..N with no gaps or duplicates.
  3. Every story carries a headline, a detail and a source.
  4. Copy budgets measured with the real fonts: lead headline/detail/why
     wrap to at most 2 lines, card headline/body to at most 2 lines.
  5. Map badges are at least 16 px apart (same placement rule as draw.py).
  6. The six-figure strip values each appear in a displayed story's
     headline or detail.
Then it writes check/preview300.png (a 300 px downscale) and crops of the
lead row, a card row, the map and the ALSO list for visual review.

Run:  python3 verify.py
Exit code 0 means ALL CHECKS PASSED.
"""

import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import draw
import stories

FAILURES = []


def check(name, ok, detail=""):
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}" + (f" -- {detail}" if detail else ""))
    if not ok:
        FAILURES.append(name)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.png")
    im = Image.open(path)
    im.load()

    # 1. format + size
    check("PNG 1024x1024", im.size == (1024, 1024), f"got {im.size}")
    check("PNG format", im.format == "PNG", f"got {im.format}")
    size = os.path.getsize(path)
    check("size <= 1 MiB", size <= 1048576, f"{size} bytes")
    check("size < 350 KB target", size < 350 * 1024, f"{size} bytes")

    # 2. numbering
    nums = [s["n"] for s in stories.STORIES]
    check("numbering 1..N sequential",
          nums == list(range(1, len(stories.STORIES) + 1)),
          f"got {nums[:5]}...{nums[-3:]}")

    # 3. every story has headline + detail + source
    missing = [s["n"] for s in stories.STORIES
               if not (s.get("headline") and s.get("detail")
                       and s.get("source"))]
    check("headline + detail + source on every story", not missing,
          f"missing on {missing}")

    # 4. copy budgets, measured with the real fonts
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lead_w = (1024 - 16 - 24) / 3.0 - 14
    card_w = (1024 - 16 - 32) / 5.0 - 12
    fh_lead = draw.font(draw.FONT_SERIF, 30)
    fd_lead = draw.font(draw.FONT_SANS, 12)
    fw_lead = draw.font(draw.FONT_SANS_I, 10)
    fh_card = draw.font(draw.FONT_SANS_B, 16)
    fd_card = draw.font(draw.FONT_SANS, 12)
    bad = []
    for s in stories.STORIES[:3]:
        if len(draw.wrap(d, s["headline"], fh_lead, lead_w)) > 2:
            bad.append(f"lead {s['n']} headline")
        if len(draw.wrap(d, s["detail"], fd_lead, lead_w)) > 2:
            bad.append(f"lead {s['n']} detail")
        if len(draw.wrap(d, s["why"], fw_lead, lead_w)) > 2:
            bad.append(f"lead {s['n']} why")
    for s in stories.STORIES[3:13]:
        if len(draw.wrap(d, s["headline"], fh_card, card_w)) > 2:
            bad.append(f"card {s['n']} headline")
        if len(draw.wrap(d, s["detail"], fd_card, card_w)) > 2:
            bad.append(f"card {s['n']} body")
    check("copy fits in 2 lines everywhere", not bad, "; ".join(bad))

    # 5. map badge spacing (same spiral rule as the renderer: run the
    # real draw_map on a scratch image and measure the badge centres)
    scratch = Image.new("RGB", (1024, 1024))
    dmap = ImageDraw.Draw(scratch)
    placed = draw.draw_map(dmap, (8, 0, 322, 168), stories.STORIES[:13])
    ok = True
    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            dx = placed[i][0] - placed[j][0]
            dy = placed[i][1] - placed[j][1]
            if dx * dx + dy * dy < 16 ** 2:
                ok = False
    check("map badges >= 16 px apart", ok,
          "some badges closer than 16 px" if not ok else "")

    # 6. strip numbers appear in a displayed story
    shown = stories.STORIES  # solver showed all 41
    text = " ".join(s["headline"] + " " + s["detail"] for s in shown)
    missing_stats = []
    for val, _lab in stories.STATS:
        needle = val.replace("\u2013", "-").replace("$", "").replace(",", "").lower()
        hay = text.replace("\u2013", "-").replace("$", "").replace(",", "").lower()
        if needle not in hay:
            missing_stats.append(val)
    check("strip numbers all appear in stories", not missing_stats,
          f"missing {missing_stats}")

    # ---- visual review artefacts ----
    os.makedirs(os.path.join(here, "check"), exist_ok=True)
    small = im.resize((300, 300), Image.LANCZOS)
    small.save(os.path.join(here, "check", "preview300.png"))
    crops = {
        "crop_leads.png": (0, 190, 1024, 440),
        "crop_cards.png": (0, 440, 1024, 690),
        "crop_map_also.png": (0, 690, 1024, 900),
        "crop_datecheck.png": (0, 890, 1024, 1024),
    }
    for name, box in crops.items():
        im.crop(box).save(os.path.join(here, "check", name))
    print(f"wrote check/preview300.png + {len(crops)} crops")

    if FAILURES:
        print(f"FAILED: {len(FAILURES)} check(s): {', '.join(FAILURES)}")
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
