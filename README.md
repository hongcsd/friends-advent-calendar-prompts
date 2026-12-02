# Friends Advent Calendar Prompts & 2026 Open Dataset

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24738384.svg)](https://doi.org/10.5281/zenodo.24738384)

A clean, open-licensed dataset of **120 concise friends advent calendar note ideas** (all verified `<= 200` characters) across 6 real-world categories, paired with a **2026 online friends advent calendar comparison CSV** and a zero-dependency Node.js CLI to draw balanced 24-door sets.

Maintained alongside [OurFriendsAdvent](https://ourfriendsadvent.com/) — a free, password-free online friends advent calendar where your friends secretly fill 24 doors for December 1–24. Browse the web edition of these prompts at [ourfriendsadvent.com/ideas](https://ourfriendsadvent.com/ideas).

## What's Included

| File | Records | Description | License |
|---|---|---|---|
| `data/friends-advent-calendar-notes-2026.csv` | 120 | Clean UTF-8 prompt table (`id`, `category`, `tone`, `char_count`, `anonymous_friendly`, `prompt_text`) | CC BY 4.0 |
| `data/friends-advent-calendar-notes-2026.json` | 120 | Structured JSON edition with metadata and verified character counts | CC BY 4.0 |
| `data/online-advent-calendar-tools-2026.csv` | 5 | Publicly verified feature comparison of online advent calendar tools for friends (multi-friend filling, no-login flow, free tier, anonymous notes, server spoiler lock) | CC BY 4.0 |
| `index.mjs` | — | Zero-dependency ESM library & CLI to generate a deterministic 24-door set | MIT |

## Categories (20 notes each)

- `gratitude` — warm, specific thank-you notes
- `inside-jokes` — playful friend-group banter
- `long-distance` — notes for friends across cities and time zones
- `mini-challenges` — tiny daily December prompts & cozy dares
- `nostalgia` — shared memory callbacks
- `anonymous-compliments` — designed for "Secret Friend" hidden-name doors

## Quick Usage (Zero Dependencies, Node 18+)

```bash
# Draw a balanced 24-door set
node index.mjs

# Filter by category or anonymous-only doors
node index.mjs --category long-distance
node index.mjs --anonymous

# Run verification tests
npm test
```

```js
import { pick24DoorSet } from "./index.mjs";

const doors = pick24DoorSet({ anonymousOnly: true, seed: 2026 });
console.log(doors[0]);
```

## Methodology & Data Hygiene

- Every note is written specifically for short-form digital advent calendar doors (`<= 200` plain-text characters, zero links, zero spam).
- Character counts are programmatically verified by `build_dataset.py` and `npm test`.
- Tool comparison facts in `data/online-advent-calendar-tools-2026.csv` were verified against live product pages on `2026-12-02` and are intended for factual comparison.

## License

- Dataset files under `data/`: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
- Code (`index.mjs`, `test.mjs`, `build_dataset.py`): MIT License
