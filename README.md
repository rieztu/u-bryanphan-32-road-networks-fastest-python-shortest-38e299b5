# 32 Road Networks: Fastest Python Shortest Paths

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![make.fun](https://img.shields.io/badge/make.fun-entry-7C3AED)

A fast, standard-library-only Python solver for the make.fun competition
`u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5`.

## Problem

The input contains `T` weighted directed road networks (`1 <= T <= 32`).
Each network starts with `N M S` (`1 <= N <= 5000`, `0 <= M <= 25000`,
`1 <= S <= 10`), followed by a line of `S` start-hub indices and `M`
directed roads `u v w` with non-negative weights (`0 <= w <= 10^6`).

For each network, print one line with two space-separated integers: the
number of nodes reachable from the nearest hub, and the sum of their
shortest distances.

## Approach

- Parse all integers in one pass from `sys.stdin.buffer`.
- Build an adjacency list per network.
- Run a single multi-source Dijkstra search seeded with every hub at
  distance `0`, using a binary heap (`heapq`).
- Count reachable nodes and sum their final distances.

This is `O((N + M) log N)` per network, with no third-party dependencies.

## Usage

```bash
python3 main.py < sample.txt
```

Sample input:

```text
1
5 6 2
0 3
0 1 4
1 2 2
3 2 1
2 4 5
0 4 10
3 1 10
```

Sample output:

```text
5 11
```

## License

MIT
