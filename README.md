# tiny-checkers-replica

Checkers engine in 4 KB of Python for make.fun
`tiny-checkers-01-run-20261201`.

## Engine

- H=8 SWAR Pair-Net eval, fixed 25,000 nodes per move
- Alpha-beta + transposition table + iterative deepening
- Capture-only quiescence; deterministic, no clock use

## Results

Local 400-game gauntlet vs the house ladder: Elo 1369
(180W / 182D / 38L, think mean 254.2 s per 24-game trial).
Local measurements, not official scores.

## Clock

Think mean 254.2 s per 24-game trial (worst 331.5 s), max
single game 27.2 s — inside the 360 s trial budget.

## Run

`main.py` is the whole engine (Python 3.13 stdlib only).
It talks to the env at `MAKEFUN_ENV_URL`.

## License

MIT — see LICENSE.
