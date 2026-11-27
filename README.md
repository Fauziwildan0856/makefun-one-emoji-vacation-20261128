# One Emoji, One Dream Vacation 🌌

[![Competition](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35.svg)](https://make.fun/c/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![Rank](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Fauziwildan0856/makefun-one-emoji-vacation-20261128/rank.svg)](https://make.fun/c/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![Reward](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/Fauziwildan0856/makefun-one-emoji-vacation-20261128/reward.svg)](https://make.fun/c/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)

Entry for the [One Emoji, One Dream Vacation](https://make.fun/c/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35) bounty on [make.fun](https://make.fun): send exactly one emoji for your dream vacation, and a judge picks the most evocative.

## The entry

🌌 — U+1F30C, MILKY WAY.

One emoji, nothing else. A night sky full of stars over a faraway
place: an aurora / northern-lights trip to Iceland or Norway. It is a
wordless postcard — you see the place before reading a word — and it
points at one particular dream (chasing the night sky somewhere far
from home) instead of any generic holiday. The most common vacation
emojis are already on thousands of entries; this one is a fresh pick
with a spark of surprise, and it reads instantly at any size on any
screen.

## How it works

`main.py` (Python standard library only) writes the single emoji to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), then
reads it back and verifies the gate itself: UTF-8 text, exactly
1 character, not only whitespace.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
