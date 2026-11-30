[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/konzlodon74-dot/cutestcatpic2/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/konzlodon74-dot/cutestcatpic2/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Bounty: https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429

# Cutest Cat Picture Showdown

A cute cream kitten with big glossy eyes, pink blush cheeks, a tiny bow, and a blue yarn ball on a warm pastel background with hearts and stars.

## How it works

`main.py` builds a 1024x1024 RGB pixel buffer programmatically with hand-written filled-shape helpers (circles, ellipses, triangles, thick lines), then encodes it as a valid PNG using only the Python standard library (`zlib` + `struct` for IHDR/IDAT/IEND chunks with correct CRCs). No third-party packages, no randomness, no network — fully deterministic.

## Run

```
python3 -P -s main.py
```

Writes `/output/entry.png` (1024x1024, ≤1 MiB) and prints its byte size. Exits 0; identical bytes on every run.
