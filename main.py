#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz — fastest Kruskal solver.

Reads /input/<id>.in (single file), writes total MST weight (or -1 if the
graph is disconnected) to /output/<id>.out. Python 3.13, stdlib only, no
network, no stdin/stdout use. Weights are exact Python ints (up to 2**62
each, totals can exceed 2**63), never floats.
"""

import os

# Input/output locations. The make.fun harness mounts the case input at /input
# and expects the answer at /output (docker driver / server). Under the
# process driver those mounts are passed as MAKEFUN_INPUT_DIR /
# MAKEFUN_OUTPUT_DIR environment variables instead, so honour them first.
IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR") or os.environ.get("MST_INPUT_DIR", "/input")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MST_OUTPUT_DIR", "/output")


def main():
    names = os.listdir(IN_DIR)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    in_path = os.path.join(IN_DIR, in_name)
    if in_name.endswith(".in"):
        out_name = in_name[:-3] + ".out"
    else:
        out_name = in_name + ".out"
    out_path = os.path.join(OUT_DIR, out_name)

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0] if nums else 0

    if n <= 1:
        result = 0
    else:
        # Build edge list as (weight, u, v); skip self-loops (u == v).
        # Keep every edge, including weight 0 and duplicates.
        edges = []
        append = edges.append
        total_tokens = len(nums)
        for i in range(2, total_tokens - 2, 3):
            u = nums[i]
            v = nums[i + 1]
            if u != v:
                append((nums[i + 2], u, v))

        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            # find(u) with path halving, iterative (no recursion)
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            # find(v) with path halving
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                # union by size
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break

        result = total if taken == need else -1

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(str(result))
        f.write("\n")


if __name__ == "__main__":
    main()
