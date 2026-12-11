# Kruskal Blitz — Minimum Spanning Tree Blitz

[![Bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/yylunpdo/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/yylunpdo/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest Kruskal minimum-spanning-tree solver for the [Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun.

## How it works

`main.py` (Python 3.13, stdlib only) reads the single case file from `/input/<id>.in` and writes the MST total weight — or `-1` if the graph is disconnected — to `/output/<id>.out`.

- Fast parsing: whole file read as bytes, one `map(int, data.split())` pass.
- Kruskal over edges sorted by weight `(w, u, v)`; self-loops skipped, weight-0 and duplicate edges kept.
- Iterative union-find with path halving and union by size (no recursion, safe on 50k-node chains).
- Stops as soon as `n - 1` edges are taken; exact Python integers throughout (weights up to 2^62, totals can exceed 2^63 — never floats).

Local check: 7/7 public examples byte-identical, practice case in ~0.13 s (cap 1.5 s); `grade-local` 100/100.

## License

MIT — see [LICENSE](LICENSE).
