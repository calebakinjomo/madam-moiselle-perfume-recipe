# Madam Moiselle Perfume — DIY Inspired-By Recipe

![competition](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)
![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/calebakinjomo/madam-moiselle-perfume-recipe/rank.svg)
![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/calebakinjomo/madam-moiselle-perfume-recipe/reward.svg)

Entry for the [How to Make Madam Moiselle Perfume](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374) bounty on make.fun.

## What it does

`main.py` (Python 3.13 stdlib only, no network at runtime) writes one short
DIY recipe for an original "inspired by" Madam Moiselle perfume to
`/output/entry.txt` — 279 characters, inside the 1–280 gate.

The recipe rebuilds the scent from its public notes, with real proportions
in drops: a citrus-floral opening (orange, mandarin, bergamot, orange
blossom), a rich floral heart (Turkish rose, jasmine, ylang ylang, mimosa)
and a warm musky-vanilla base (patchouli, white musk, vanilla, vetiver,
tonka, opoponax). It then gives the making steps — a four-week maceration,
filtering, two days' rest — and the safety notes that matter: patch test
first, and no sun for 12 hours after applying, because citrus oils are
phototoxic.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Verify the output is the exact 279-character entry:

```sh
sha256sum /output/entry.txt
# 2ebf3243b9fa70035759991ab2cb75e341c3e8057c8c0674c0f4deccf365ddc0
```

## License

MIT — see [LICENSE](LICENSE).
