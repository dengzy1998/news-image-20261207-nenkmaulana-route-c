# news-image-20261207 — Route C: Map-led edition

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/dengzy1998/news-image-20261207-nenkmaulana-route-c/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/dengzy1998/news-image-20261207-nenkmaulana-route-c/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

One image that sums up Monday 7 December 2026's world news, as a single
broadsheet page: masthead, hero, a LARGE numbered world map with the
stories grouped by region around it, a numbers strip, a 4×3 grid of
illustrated cards, a one-liner strip, a UTC timeline of when the news
broke, a DATE CHECK of deliberately excluded older stories, and a footer
defining the source labels.

## The day

- **Hero:** Israel kills Hamas military chief Nafiz Sobaih in a pre-dawn
  Gaza City strike — confirmed by both sides; six died in all.
- **Also:** five tankers ablaze in the Strait of Hormuz, Barrick halting
  its Reko Diq mine after 8 hostages were killed, the full 958-page
  Man City verdict, Verstappen's finale win in Abu Dhabi, Bitcoin back
  to $46,500, Kyiv hit for a fourth day, 72 killed in Nigeria's Plateau
  state — and 12 more stories in the one-liner strip.

25 stories, 7 regions, 13 illustrated cards, 6 claims flagged CLAIM
(asserted, not independently verified). Every story is verified live
and logged with source + date in [stories.md](stories.md).

## How it is built

`python3 render.py` draws `entry.png` (1024×1024, PIL) from the story
ledger in `stories.py`. A FIT gate measures every text element before
drawing it: any overflow is a build failure, never a silent truncation.
Two runs produce byte-identical output (sha256 in BUILD-NOTES.md).

`main.py` (Python 3, stdlib only) copies `./entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, validating the PNG signature, the
1024×1024 cap and the 1 MiB cap first.

```sh
python3 render.py            # writes entry.png (FIT gate must pass)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies entry.png to out/entry.png
```

## Bounty

[Today's News in One Image, 7 December 2026, on make.fun](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
— "Sum up Monday 7 December 2026 in a single page", $4 across 10 paid places.

---

Built for the [make.fun](https://make.fun/?ref=01wh7qnm) bounty.
