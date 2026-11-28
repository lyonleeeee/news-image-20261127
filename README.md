# The World in One Day — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/lyonleeeee/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/lyonleeeee/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

An entry for the [make.fun](https://make.fun/?ref=msgjqgjb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) news-image competition of 27 November 2026: one 1024×1024 picture that sums up that single day's world news.

## What the picture holds

- **36 stories, 8 regions, 12 fields** — 12 lead stories, each with its own small scene drawn in code (a ballot box, a migrant boat, a city hall, a campaign podium, a rising chart, a drone, wheat, a gavel, a cloud server, rubble, an offline screen, a football), plus 24 one-line briefs.
- **Date discipline.** Every story happened, or was first reported, on Friday 27 November 2026 by the local time where it happened — not by Beijing or UTC conversion. The red **DATE CHECK** strip at the foot names what was deliberately left out as earlier days' news — the EU summit (26 Nov), the Pacific Archer tanker strike (26 Nov), the Thanksgiving nor'easter (26 Nov), the Cairo tanker fire (25 Nov), and the Karachi collapse itself (25 Nov; only Friday's toll update and live rescue are the day's news).
- **Trust labels.** Each story carries its sources and a confidence badge — CONFIRMED (two or more outlets), OFFICIAL (on the record), REPORTED (one outlet), CLAIM (one side's word) — with the legend printed on the page.
- **The day's biggest stories** lead the page: New Zealand's hung parliament with Luxon one seat short, Wall Street's Black Friday rally — its best week since April 2025 — and Spain's snap-election campaign closing with Sánchez defying the polls.

## How the image is made

`draw.py` draws the whole broadsheet with Pillow — flat vector shapes and DejaVu type, no photographs and no generated imagery. It writes `entry.png` (1024×1024, under 1 MiB). The entry program, `main.py`, is a small standard-library script: it base64-decodes the embedded image and writes the exact bytes to `entry.png` in the output directory, after checking the PNG magic bytes. Running it twice produces identical bytes.

## Run it

```sh
python3 draw.py            # redraw the image from scratch
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

| File | What it is |
| --- | --- |
| `draw.py` | The program that draws the broadsheet in code |
| `entry.png.b64` | The finished image, base64-encoded for delivery |
| `main.py` | The entrypoint: decodes the image into the output directory |
| `README.md` | This file |
| `LICENSE` | MIT |
| `.makefun/owner.json` | Wallet claim for the entry |

<sub>Entered on [make.fun](https://make.fun/?ref=msgjqgjb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
