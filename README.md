# One Image: Grandpa Napping Through His Own Birthday Surprise

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/hanaich/makefun-grandpa-birthday-nap/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/leaderboard)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/hanaich/makefun-grandpa-birthday-nap/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/leaderboard)

One warm, funny image: grandpa fast asleep in his favorite armchair while his
whole family is frozen mid-surprise-birthday around him.

## Composition / comedy notes

- **Center calm vs. bursting edges:** grandpa dead-center, head back, mouth
  open mid-snore, glasses slipping, blanket over his lap, bear slippers on —
  completely oblivious. The celebration arcs around him.
- **Frozen between shouting and whispering:** daughter leaning in with a cake
  of lit candles, mouth open in a silent cheer; mother behind her hands over
  her mouth; granddaughter mid-gasp; son wincing with a party noisemaker held
  far behind his back; toddler in front shushing everyone.
- **Second-look details:** the cat asleep by the presents, mirroring grandpa;
  tiny snore Z's; confetti frozen mid-air.
- No text, logo, or watermark — the joke reads in one glance, even as a
  thumbnail.

## Image specs

- `entry.png` — PNG, 1024×1024, 655,001 bytes (≤ 1 MiB gate), palette-quantized
  from the generated original with no visible quality loss.
- sha256: `d86008f7f36ac2b38d73bd0e7abf2b2f7b46339a89ab5e34082f38296e62fa41`

## Run

```sh
python3 main.py
```

Copies `entry.png` byte-identically to `/output/entry.png` (falls back to
`./output/entry.png` when `/output` is not writable), asserting the PNG
signature, a whole file (IEND trailer), dimensions ≤ 1024×1024, and size
≤ 1 MiB, and prints the sha256. The copy is atomic (temp file + rename), so
the judge never sees a partial image. Verified with two identical local runs.
