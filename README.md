# News-Image 25 November 2026 — Numbers variant (b29)
# 50 stories, 10 regions, 1024x640, under 1 MiB.

[![News Image](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b29-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b29-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

## The World in Numbers — Wednesday 25 November 2026

Fifty stories told through their numbers: three heroes lead the front page,
then a 47-row numbers table covering ten regions (US, China, Korea, Asia,
Europe, Mideast, Africa, Latam, Tech, Space).

Heroes:

1. **Trump tariffs** — 14 partners hit, China faces **20%**.
2. **AI chip selloff** — Kospi **-6.16%** to 4,697.51; Samsung -9.87%,
   SK Hynix -11.05%.
3. **Shenzhou-24** — first foreign astronaut aboard Tiangong:
   Muhammad Zeeshan Ali of Pakistan (**1ST**).

Every story carries a number badge and a source tag:
**C** = confirmed, **R** = reported, **CL** = claimed.

## Build

```sh
python3 gen.py   # renders entry.png (1024x640)
```

`main.py` is stdlib-only and copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png`.
