# makefun-u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1

[![make.fun · Today's News in One Image](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/gregorionainggolan8-tech/makefun-u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/gregorionainggolan8-tech/makefun-u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A newspaper front page summing up the world's news of **Sunday, 6 December 2026** — five verified stories from the day's news cycle, each with its source and date on the page:

1. **Gambia votes by marble** — 1.1 million voters drop glass marbles into drums as Adama Barrow seeks a third term; results expected Sunday night (Reuters).
2. **Trump names Waltz press secretary** — UN Ambassador Mike Waltz takes the White House podium from 1 January 2027 (Associated Press).
3. **26 killed in Guangdong tunnel fire** — a lorry fire in a highway tunnel, one of China's deadliest road tunnel fires (Xinhua / state media).
4. **Hezbollah vows more protests in Beirut** — Naim Qassem's campaign against the government; a grenade attack injures three soldiers (Reuters).
5. **Marchand smashes the medley world record** — 3:52.23 in the 400m medley; Kate Douglass breaks the 50m freestyle record twice (Reuters).

One older story is kept only as a clearly labelled background strip: the U.S. F-16 down near the Strait of Hormuz, first reported Friday 4 December 2026 (Wall Street Journal / CBS News).

## How it works

`main.ts` (Node 22, standard library only) copies the shipped image
`frontpage.png` (1024×1024 PNG) byte-for-byte to `/output/entry.png`.
The page was drawn at build time by `render.py` (Python + Pillow, also in
this repository) from the researched stories baked into it. No network,
no randomness, no model calls at run time — two runs write identical bytes.

## Competition

[Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
