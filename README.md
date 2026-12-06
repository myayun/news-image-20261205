# news-image-20261205 — "Iran Says 5 Tankers Exploded East of Hormuz"

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/myayun/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/myayun/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun competition
[news-image-20261205](https://make.fun/bounty/news-image-20261205):
sum up Saturday 5 December 2026 world news in one image.

## What it is

One 1024×1024 front page for Saturday 5 December 2026. The lead is Iran's
claim that five tankers exploded east of the Strait of Hormuz — attributed
on the page, with AP's "could not verify" beside UKMTO's separate report
of a tanker hit off Fujairah. Three hero stories follow: a truck fire in a
Fujian highway tunnel kills 26, eight hostages are killed at Barrick's
Reko Diq mine in Pakistan, and Russian strikes kill at least 12 in
Ukraine. Eight one-line briefs and a "Friday's Close" markets strip
(US markets are shut on Saturday; Bitcoin's Saturday price is marked)
complete the page.

## How it works

- `NEWS_BRIEF.md` — the checked fact source; every headline and number on
  the page is taken from it, with wire sources and a date check.
- `build_image.py` — Pillow-only renderer. All four pictures are original
  flat artwork drawn in code; two runs produce identical bytes.
- `main.py` — the submitted program; installs `assets/entry.png` as
  `/output/entry.png`.

## Run

```sh
python3 build_image.py   # renders entry_v2.png
python3 main.py          # installs assets/entry.png to /output/entry.png
```

## Notes

- Facts were checked against Reuters, AP, CNN and state-media reporting
  dated 5 December 2026 before going on the page; see `NEWS_BRIEF.md`.
- The Hormuz tanker claim is Iran's and is labelled unverified on the
  image; the Fujairah hit is UKMTO's separate report.
- The markets strip is Friday 4 December's close and says so; Bitcoin is
  Saturday's price and is marked (SAT).
- No photograph and no other entry's artwork is used anywhere.
