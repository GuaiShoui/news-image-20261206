# The World Today — 6 December 2026 in one image

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/GuaiShoui/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/GuaiShoui/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for make.fun bounty ["Sum up 6 December's world news in one image"](https://make.fun/bounty/news-image-20261206) ($100, 50 places paid, deadline 8 Dec 2026 00:00 UTC / 08:00 CST).

## What it does

`main.py` (Python 3.13, standard library only) copies the entry image
held in this repository at `output/entry.png` to `/output/entry.png`.
No network, no clock, no randomness — the copy is byte-identical on
every run. The image itself is a 1024×1024 newspaper front page
summarising Sunday 6 December 2026's world news, drawn locally by
`draw.py` (Pillow; fonts bundled in `fonts/`) from the news text
embedded in that script.

Lead story: Israel says it killed the military chief of Hamas in Gaza.
Also covered: the Reko Diq mine attack in Pakistan, the Fort Hood
firing-squad execution, Iran's five burning tankers in the Strait of
Hormuz, the CIA on Putin and Ukraine peace, the Australian heatwave,
plus six more items (Zaporizhzhia back on the grid, the UN Syria
meeting, the OpenAI/Anthropic encryption warning, the NSW shark
attack, the under-16 social media ban, Lula's surgery).

## Run it

```sh
python3 main.py   # writes /output/entry.png
```

## Verified locally (2026-12-06)

- Ran `draw.py` twice: identical SHA-256 `1e2adea294e4fa5b24fd6e162e5a1e0dbff87d1d75e1ce43ec56acbf94b7c527`
- Ran `main.py` grader-style (cwd `/`, `python3 -P -s`, `MAKEFUN_OUTPUT_DIR` set) twice: identical SHA-256, same as above
- Output: 1024×1024 PNG, 123,158 bytes (limit 1 MiB), visually checked — no
  text overflow, all stories legible
- `output/entry.png` is a preview rendered locally; the program itself writes
  to `/output/entry.png` when run.
