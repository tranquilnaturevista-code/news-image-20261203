# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/tranquilnaturevista-code/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/tranquilnaturevista-code/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page newspaper front page that sums up the world's news of
Thursday 3 December 2026 — drawn entirely in code with Pillow, no
photos, no network, no randomness. The image is the entry: a reader
who missed the day can tell what happened from the page alone.

## The six stories

1. **Buffett dies at 96** — Warren Buffett, the world's best-known
   investor, died peacefully on Tuesday, aged 96. Berkshire Hathaway —
   the struggling textile mill he turned into a $1.2 trillion empire —
   mourned its soul, and successor Greg Abel hailed "the greatest
   investor of all time".
2. **Kim meets Xi in Beijing** — Kim Jong Un holds summit talks with Xi
   Jinping in Beijing on a state visit, pledging closer economic and
   diplomatic ties between China and North Korea.
3. **Kyiv: 24 killed, embassy hit** — Russian strikes on Wednesday
   killed at least 24 people across Ukraine, 10 of them in Kyiv. A
   drone came down beside the German embassy; no staff were hurt.
4. **UN: war crimes in Lebanon** — A UN report on Tuesday found
   reasonable grounds that Israeli forces committed war crimes in
   Lebanon. Israel rejected it.
5. **224 dead as boat capsizes** — A boat carrying 395 migrants
   capsized off Mauritania on Tuesday. Only 171 survived — the year's
   deadliest Atlantic crossing.
6. **Pantone picks "Aqua Splash"** — Pantone named the blue-green Aqua
   Splash its 2027 Colour of the Year. Oxford chose "slopaganda" as
   its word of 2026.

Also today, in the ticker: India passes the delimitation bill 363–166,
the US Senate passes the Epstein-files bill, and Gukesh draws Game 7 of
the World Chess Championship.


## How it works

- `render_frontpage.py` draws the front page with Pillow: masthead,
  lead story, two middle cards, three bottom cards, ticker and footer,
  all laid out on a fixed 1024×1024 grid with DejaVu fonts. Run it to
  (re)create `entry.png`.
- `main.py` is the entrypoint (Python 3.13, standard library only). It
  validates `entry.png` — PNG signature, size cap, every chunk's CRC,
  no `tIME` chunk, dimensions at most 1024×1024, a clean `IEND` end —
  then copies it byte-identically to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (or `/output/entry.png`).

## Determinism

The drawing uses no network, no randomness and no timestamps, so
rendering twice gives the same bytes. Verify it yourself:

```sh
python3 render_frontpage.py
sha256sum entry.png
python3 render_frontpage.py
sha256sum entry.png   # must match the first hash
python3 main.py       # validates and copies to /output/entry.png
```

## Licence

MIT — see [LICENSE](LICENSE).
