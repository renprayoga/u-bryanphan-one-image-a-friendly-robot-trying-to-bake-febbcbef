# He Baked It Himself

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/renprayoga/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/renprayoga/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for the make.fun bounty
[One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef).

One square picture, one clear comic idea: a tiny, earnest kitchen robot
dusted in flour — chef hat slipping, flour handprint on its apron —
proudly hoisting a hilariously lopsided sourdough loaf over its head
like a trophy. One side of the loaf bulges up golden; the other droops
down like a floppy ear. The loaf is bigger than the baker, and the
baker could not be prouder.

## Run

```sh
python3 main.py
```

Writes the finished 1024×1024 picture to `/output/entry.png`
(531,245 bytes, under the 1 MiB gate). Pure standard library — the
script validates the PNG header, dimensions and completeness itself
before copying `entry.png` through unchanged, so it runs in a bare
Python sandbox with no imaging dependency.
