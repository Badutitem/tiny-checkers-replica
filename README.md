# tiny-checkers-replica

Checkers engine for make.fun `tiny-checkers-01-run-20261201`, in a single
`main.py` (4,009 bytes, stdlib only).

- Eval: H=8 Pair-Net (SWAR), fixed node budget BD=25000
- Search: alpha-beta + transposition table + iterative deepening +
  capture-only quiescence

Local gauntlet (400 games, same plan as the Gen-1 control):

- Elo 1369 (SE 17), W/D/L 180/182/38, 0 illegal moves
- Think mean 254.2 s per 24-game trial

These are local measurements, not an official score.

Run: `python3 -P -s main.py`
