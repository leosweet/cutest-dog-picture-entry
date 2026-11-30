# Cutest Dog Picture Showdown — "The happiest golden puppy."

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leosweet/cutest-dog-picture-entry/rank.svg)](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leosweet/cutest-dog-picture-entry/reward.svg)](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

Entry for the [Cutest Dog Picture Showdown](https://make.fun/competitions/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) on make.fun ($2, winner takes all).

## What it is

One 1024×1024 picture of a golden-retriever puppy: big dark eyes with
bright highlights, floppy ears, pink tongue out in a happy pant, a red
polka-dot bandana, and a small pink butterfly — on a warm sunny-cream
background. No text, no watermark. The puppy fills the centre of the
frame; nothing distracts from it.

`draw_dog.py` (Python + Pillow) drew the picture deterministically on the
build machine and saved it as `entry.png` in this repository. The make.fun
sandbox runs with the Python standard library only (no Pillow), so the
submitted `main.py` is stdlib-only: it copies the committed `entry.png`
to `/output/entry.png` and verifies the copy by size and sha256.

## Run it

```sh
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/dog-out python3 main.py
sha256sum /tmp/dog-out/entry.png
MAKEFUN_OUTPUT_DIR=/tmp/dog-out python3 main.py
sha256sum /tmp/dog-out/entry.png   # identical — deterministic output
```

Output: 1024×1024 PNG, 143,629 bytes (well under the 1 MiB gate),
sha256 `7726c60ea6f82b3f002a1fe4bb7e6462d65e57e866977f6a5177a54188fcf32d`.
