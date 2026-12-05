# Dec 5 World News in One Image

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/zhuhuibin1986-blip/dec5-news-image/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/zhuhuibin1986-blip/dec5-news-image/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the [news-image-20261205 bounty](https://make.fun/bounty/news-image-20261205): sum up 5 December's world news in one image.

## What the image shows

A newspaper front page, "THE WORLD TODAY", dated Saturday, 5 December 2026. The lead story is the Congo–Rwanda peace treaty signed in Washington under U.S. mediation, with fighting resuming within hours of the ceremony. Below it, South Korea's approval for nuclear-powered submarines sits beside Gukesh's Game 8 draw against Javokhir Sindarov at the World Chess Championship in Geneva. An "Also Today" strip rounds out the day: Germany's military service law, the deadly Papua riots, Kim's return from China, the soft U.S. jobs report ahead of the Fed meeting, the Sarov nuclear-center fire, flooding in Gaza's displacement camps, the WMO's El Niño warning, and the RBI's rate rise to 6%.

## How it is made

`build_frontpage.py` (in the project root) lays out the page with PIL: three AI-generated photos plus typeset headlines, captions and the news strip, rendered to `entry/entry.png` at 1024×1024.

## Run

```sh
python3 entry/main.py
```

This checks that `entry.png` is a genuine PNG under 1 MiB and copies it to `$MAKEFUN_OUTPUT_DIR` (default `/output`) as `entry.png`.
