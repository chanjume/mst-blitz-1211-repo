"""Minimum spanning tree solver (Kruskal) for make.fun MST Blitz.

Reads one graph from /input/<id>.in (the only file in /input) and writes
the exact MST total weight, or -1 when the graph is disconnected, to
/output/<id>.out. Python 3.13, standard library only, no network.

Input format: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). The total may exceed 2**63, so exact Python ints are used
throughout -- never floats, never truncated widths.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve() -> None:
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    case_id = names[0][:-3] if names[0].endswith(".in") else names[0]
    with open(in_path, "rb") as fh:
        data = fh.read()

    # Parse lazily: map(int, ...) over the split bytes, consumed three at
    # a time into (weight, u, v) triples. Sorting by weight only (stable)
    # is faster than full tuple comparison; equal weights keep input order
    # and every MST has the same total, so the answer is unaffected.
    it = map(int, data.split())
    n = next(it)
    m = next(it)

    if n == 1:
        answer = 0
    else:
        edges = [(w, u, v) for u, v, w in zip(it, it, it)]
        edges.sort(key=lambda e: e[0])

        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size

        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue
            # find(u) with path halving, inlined for speed
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            ru = u
            # find(v) with path halving, inlined for speed
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            rv = v
            if ru != rv:
                # union by size
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    out_path = os.path.join(OUTPUT_DIR, case_id + ".out")
    with open(out_path, "w") as fh:
        fh.write(str(answer))
        fh.write("\n")


if __name__ == "__main__":
    solve()
