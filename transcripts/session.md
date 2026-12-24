# Session Transcript — Cat Did Not Knock the Mug

Date: 2026-12-24

## Brief

Make a make.fun work: a physics mini-game where a cat pushes a mug toward the
edge of the table. The player controls a paw and its timing to keep the mug
from falling, with scoring and levels. Single-file playable `game/index.html`,
plus LICENSE (MIT), README, `main.py`, and this transcript.

## Design decisions

- **Core loop**: the cat on the left periodically shoves the mug right. The
  player holds to charge and releases to sweep a paw in from the right,
  shoving the mug back left. Timing and power are the whole game: too soft
  and the mug still falls off the right edge; too hard and it falls off the
  left. Both edges are lethal, so mashing full power is punished.
- **Risk/reward scoring**: surviving scores continuously, and rescuing the
  mug inside the marked danger zone near the right edge pays a "perfect save"
  bonus that scales with how close to the edge it was (up to +100). Waiting
  longer is worth more — exactly the temptation the cat wants.
- **Levels**: every 25 seconds the level rises; the cat pushes more often and
  harder, and from level 2 random wind gusts add drift. 3 lives, then a
  game-over screen with final score / level reached.
- **Physics feel**: table friction, velocity-driven mug wobble with a spring
  back to upright, and a gravity fall with rotation once past either edge.
- **Controls**: hold/release via Space, mouse, touch, or the on-screen paw
  button; `P` pauses, `R` restarts. Power meter shows charge.
- **Tech**: one self-contained HTML file, Canvas 2D, no external assets, no
  build step. `main.py` serves `game/` locally and has a `--check` mode that
  validates the bundle.

## Verification

- `python3 main.py --check` — bundle completeness and self-containment.
- Inline JavaScript extracted and syntax-checked with `node --check`.
- `main.py` byte-compiled with `python3 -m py_compile`.
