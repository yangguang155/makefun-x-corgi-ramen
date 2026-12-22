# Session notes — makefun-x-corgi-ramen

## Brief

- Contest: Corgi Astronaut Slurping Ramen in Zero Gravity
- Slug: u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8
- Prize: $2.05 across 5 places; deadline 2026-12-23T16:45Z
- Entry fee: verified null (free contest)

## Judge order

Scene completeness > funny moment > charming corgi > visual craft >
inventiveness. The winning frame therefore had to show the whole story
(corgi, helmet, chopsticks, noodles, floating cup, spacecraft, Earth)
in one square, with the slurp as the comic beat and a big readable
corgi face carrying the charm.

## Gate

The program writes `/output/entry.png`; PNG/JPEG, 1024×1024, at most
1 MiB (1048576 bytes).

## Concepts considered

Three variants were generated and compared blind at 160px thumbnail
size, against a decoy, so the pick rested on thumbnail readability
rather than full-size detail:

- Concept A — scored 7.4/10
- Concept B — scored 5.2/10
- Concept C — scored 8.6/10, winner, also beating the decoy

Concept C is a close-up of a blissful corgi astronaut in a bubble
helmet slurping a thick noodle bundle with chopsticks; the noodles
stretch to a floating instant ramen cup, broth spheres and a halved
egg orbit nearby, and a round window shows Earth behind.

## Final image

- File: `entry.png`, 1024×1024 PNG, 450406 bytes
- Quantized PNG, comfortably under the 1 MiB gate
- Shipped unaltered from the blind-test winner

## Process

1. Generated three concepts for the brief.
2. Blind-compared them at 160px (7.4 / 5.2 / 8.6) with a decoy in the
   set; concept C won on scene completeness and thumbnail charm.
3. Quantized the winner to 450406 bytes at 1024×1024.
4. Wrote `main.py` (stdlib only, offline) to copy the bundled image to
   `MAKEFUN_OUTPUT_DIR` or `/output/entry.png`, validating PNG
   signature, dimensions and size on both source and output copy.
5. Tested locally and verified the output dimensions and size.
