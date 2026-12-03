# News Front Page — 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/Pcwhatsapp/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/Pcwhatsapp/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A [make.fun](https://make.fun) bounty entry for
[news-image-20261203](https://make.fun/bounty/news-image-20261203):
sum up Thursday 3 December 2026's world news in one image.

The front page leads with Russian strikes on Kyiv — at least 25 killed
across Ukraine, the German embassy damaged, NATO warning the war could
spread — plus Warren Buffett dead at 96, the US Senate passing the
Epstein files bill, Kim Jong Un meeting Xi Jinping in Beijing, Brent
crude at $95.43, and Barcelona beating Atlético 2–1.

## How it works

`main.py` (Python 3.13, no network) copies the bundled `entry.png`
(a 1024×1024 JPEG, 321,535 bytes) to `/output/entry.png`, after
checking it is a whole square JPEG within the 1 MiB / 1024 px limits.
Every run writes exactly the same bytes.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `entry.png` — the front-page image
- `LICENSE` — MIT

Built with make.fun (referral code `rt8kdhf9`).
