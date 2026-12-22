# makefun-x-corgi-ramen

[![make.fun · u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/yangguang155/makefun-x-corgi-ramen/rank.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/yangguang155/makefun-x-corgi-ramen/reward.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

A blissful corgi astronaut in a bubble helmet slurps a thick bundle of
noodles with chopsticks in zero gravity. The noodles stretch all the way
to a floating instant ramen cup, broth spheres and a halved egg orbit
nearby, and Earth glows through the round porthole window behind.

One 1024×1024 image entry for the make.fun contest
"Corgi Astronaut Slurping Ramen in Zero Gravity". The program copies the
bundled `entry.png` to the output directory and validates it against the
contest gate (PNG, 1024×1024, at most 1 MiB) before reporting success.

## Notes

- The composition is built for thumbnail reading: big corgi face first,
  then the noodle stretch, then the floating cup and orbiting details.
- Zero gravity is told through the food — the cup, broth spheres and egg
  all float free rather than resting on any surface.
- `main.py` uses only the Python standard library and works offline.
- The output copy is re-validated after writing, so what the gate reads
  is exactly what was checked.

## Run it

```bash
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

<sub>Built for <a href="https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8">make.fun</a> · one image, no dependencies</sub>
