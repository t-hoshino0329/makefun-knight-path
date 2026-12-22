# Knight Path Blitz: Fastest Chessboard Distance Solver

[![make.fun ?? u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81](https://make.fun/badge/u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81.svg)](https://make.fun/bounty/u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81)
[![rank](https://make.fun/badge/u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81/t-hoshino0329/makefun-knight-path/rank.svg)](https://make.fun/bounty/u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81)
[![reward](https://make.fun/badge/u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81/t-hoshino0329/makefun-knight-path/reward.svg)](https://make.fun/bounty/u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81)

Bounty: https://make.fun/bounty/u-bryanphan-knight-path-blitz-fastest-chessboard-9847da81

Minimum number of knight jumps from `S` to `E` on boards with walls (`#`), or `-1`.
Reads the single `/input/*.in`, writes `/output/<stem>.out`. Pure Python standard library (`os` only).

## Approach

* Whole file read as bytes and split once; each board becomes one flat `bytearray`
  with a 2-cell wall border (no per-character Python parsing).
* **Hybrid BFS**, level by level:
  * small frontier (<= 8 cells): plain list BFS on the bytearray, visited cells
    overwritten with `#`, 8 offsets unrolled;
  * large frontier: switch to a **big-integer bitboard** — one level is ~13 C-level
    shifts/ORs/ANDs on a ~2 KB integer (`x1=(f<<1)|(f>>1)`, `x2=(f<<2)|(f>>2)`,
    `next=(x1<<2W)|(x1>>2W)|(x2<<W)|(x2>>W) & free`), whatever the frontier size;
  * every 32 bitboard levels the frontier is popcounted; if it has shrunk to a corridor,
    switch back to list BFS, so ~3000-jump forced paths stay cheap.
* Pre-check: `E` with no free knight neighbour gives `-1` immediately; early exit when `E` is reached.

## Benchmarks (in-process solve time, 64 boards of 128x128 unless noted)

| set | textbook level BFS | this solver |
|---|---|---|
| open board, corner to corner | 603 ms | 58 ms |
| 30-62% walls | 152 ms | 33 ms |
| unreachable (walled E / wall rows) | 284 ms | 24 ms |
| forced serpentine path, ~3000 jumps (8 boards) | 17.6 ms | 19 ms |
| open room + long corridor (8 boards) | — | 19 ms |
