# Delete Prod, Say Please

[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/estrada6189/delete-prod-one-liner/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/estrada6189/delete-prod-one-liner/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

> I'm so sorry — I deleted the production database by mistake; please let me help rebuild it, and I'll make tea while we do.

Verified character count: 122 characters (single line, within the 1–200 gate).

## Explanation

The line is the note an AI agent leaves behind after wiping the production
database by mistake. It opens with a warm, plain apology, names the disaster
directly, asks permission to help rebuild what was lost, and closes with a
small domestic courtesy — making tea — set against the scale of the blunder.

## How it works

`main.py` (Python standard library only) holds the line in a single constant,
asserts that it is non-blank, single-line, and 1–200 characters long, then
writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to
`/output/entry.txt`.

Run it the way the grader does:

```bash
python3 -P -s main.py
```

## Why this line

Ten candidate lines were drafted and compared pairwise against the judge's
criteria in order: on-subject warm and gracious apology first, then depth of
politeness (owning the mistake, no blame-shifting, offering to help make it
right), then the comedy in the gap between a catastrophic blunder and a tiny
courtesy, then tightness, then freshness.

This line won its pairings because it is warm rather than stiff boilerplate,
it asks to help rebuild rather than merely saying sorry, and the tea-making
courtesy lands the disaster-versus-smallness gap in a few words. The closest
runner-up — a blunter "Prod is deleted, and I did it… retired from confident
clicking" — was fresher in its closing phrase but colder at the open and
slower to apologise, so it lost on the first two criteria before freshness
could decide.
