# The World in One Day — Friday 4 December 2026

[![News image 4 December 2026](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/armin-arlert-win/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/armin-arlert-win/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Sum up 4 December's world news in one image — entry for the make.fun
bounty [news-image-20261204](https://make.fun/bounty/news-image-20261204).

**41 stories · 10 regions · 21 fields**, every one first reported on
Friday 4 December 2026. Three illustrated leads: Kim Jong Un rides home
from his first state visit to China in 44 years; Milei takes the
Mercosur chair in Montevideo; Sindarov leads Gukesh 5–3 in Geneva.
Ten drawn briefs, a world map with pins at the real places, 28 more
stories in the ALSO list, and a DATE CHECK that names the big stories
which belong to other days (the Huang testimony, the Turkey quake, the
Nepal toll, the El Niño warning — all 3 December).

## How it is made

`draw.py` (Python + Pillow) draws `entry.png` (1024×1024) directly onto
a pixel canvas from the structured data in `stories.py`: one painter
function per drawn story, a hand-drawn world map with numbered pins at
real longitudes and latitudes, and a layout solver that trims ALSO
items from the bottom when the page would overflow — fonts are never
shrunk below their readability floors. `verify.py` checks the format,
the numbering, the copy budgets with the real fonts, and the map badge
spacing, and writes `check/preview300.png` plus crops for review.
`main.ts` (Node 22, standard library only) copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR`.

```sh
python3 draw.py    # writes entry.png (deterministic: same sha256 every run)
python3 verify.py  # ALL CHECKS PASSED
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Referral: `r8j1sy7t`
