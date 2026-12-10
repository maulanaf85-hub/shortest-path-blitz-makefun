# Shortest Path Blitz — Fastest Solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/maulanaf85-hub/shortest-path-blitz-makefun/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/maulanaf85-hub/shortest-path-blitz-makefun/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast single-source shortest-path solver in Python 3.13 (standard library
only), built for the make.fun bounty
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## What it does

For each query `(s, t)` in one case it writes the least total weight of a
directed path from `s` to `t`, or `-1` when `t` cannot be reached from `s`.
Exact integer arithmetic throughout — answers can pass 2^53.

## How it runs

The entry point is `main.py` at the repository root. Per the bounty rules it
reads the case from `/input/<id>.in` and writes its answers to
`/output/<id>.out` (standard input/output are not used). It needs nothing
beyond the Python 3.13 standard library, runs on one CPU, and is fully
deterministic — two runs write identical bytes.

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## Algorithm

One Dijkstra run (binary heap, `heapq`) per distinct query source, with
queries grouped by source and targets deduplicated, stopping as soon as
every target asked from that source is settled:

- **Fast parsing** — the whole input is read as bytes and converted with a
  single `map(int, data.split())`.
- **No per-source O(N) reset** — distance/visited arrays are allocated once
  and reused across sources with generation stamps, so a test with hundreds
  of sources on small components stays cheap.
- **Early stop** — a source's search ends the moment its last asked target
  is popped from the heap; unreachable targets stay `-1`.
- **Cheap fast paths** — no-edge cases and `s == t` queries are answered
  without any search; self-loops (which can never improve a distance with
  non-negative weights) are dropped while building the adjacency lists.
- **Repeated pairs** — identical `(s, t)` queries share one answer.

## Local results

Graded locally against the kit's public examples (all four match the
reference outputs byte for byte) and against an independent oracle on six
synthetic hidden-style tests (many sources, road grid, many zero/one/two
weights, repeated pairs, long chain, wide fan-out). Practice example
(`p1-practice`, 13,003 nodes / 27,207 edges / 10,000 queries from 3 sources)
runs in about 0.26 s wall on this machine, well inside its 1.6 s cap.

## License

MIT — see [LICENSE](LICENSE).
