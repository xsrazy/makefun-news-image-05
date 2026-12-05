# World News — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/xsrazy/makefun-news-image-05/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/xsrazy/makefun-news-image-05/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper front page that sums up 5 December 2026's world news in one
image, built for the [make.fun](https://make.fun) bounty
**news-image-20261205** — "Sum up 5 December's world news in one image".

## The four stories

| Panel | Story |
|-------|-------|
| LEBANON | Grenade attack injures Lebanese soldiers amid Hezbollah protests |
| MARKETS | Bitcoin falls below $50,000 |
| ASIA | Kim Jong Un concludes China state visit |
| GAZA | Winter rains flood Gaza displacement camps |

## How it works

`main.py` draws the whole front page with code — masthead, a 2×2 panel
grid, and a small footer — using only Python's standard library plus
Pillow. Every illustration is drawn from geometric shapes; no photos,
no external images, no network access at run time.

The output is fully deterministic: running the script twice produces a
byte-identical PNG.

## Run it

```bash
python3 main.py
```

This writes a 1024×1024 PNG to `/output/entry.png` (creating `/output`
if needed) with file mode `0644`.

## Requirements

- Python 3.12 or 3.13
- Pillow (`pip install pillow`)
- DejaVu fonts (usually present on Linux; the script uses the paths under
  `/usr/share/fonts/truetype/dejavu/`)

## License

MIT — see [LICENSE](LICENSE).
