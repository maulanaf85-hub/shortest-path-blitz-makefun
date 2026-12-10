"""Shortest-path solver for the make.fun "Shortest Path Blitz" bounty.

Reads the single case file in /input, writes answers to /output/<id>.out.
One Dijkstra run per distinct query source, stopping as soon as every
target asked from that source is settled. Exact integer arithmetic only.
"""

import os
from heapq import heappop, heappush

INF_MARK = 0


def main():
    # The harness mounts the case at /input and the answers at /output in a
    # container; on the process driver those mounts stand in for themselves
    # in MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR (see the kit's harness).
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    stem = names[0].rsplit(".", 1)[0]
    out_path = os.path.join(out_dir, stem + ".out")

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]
    idx = 3

    ans = [-1] * q

    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        for i in range(q):
            if nums[idx] == nums[idx + 1]:
                ans[i] = 0
            idx += 2
        _write(out_path, out_dir, ans)
        return

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if u != v:  # a self-loop can never improve a distance (w >= 0)
            adj[u].append((v, w))

    # Group queries by source; within a source, by target.
    by_src = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        per_src = by_src.get(s)
        if per_src is None:
            by_src[s] = {t: [i]}
        else:
            lst = per_src.get(t)
            if lst is None:
                per_src[t] = [i]
            else:
                lst.append(i)

    dist = [0] * n
    seen = [0] * n
    want = [0] * n
    mark = 0

    for s, targets in by_src.items():
        # Queries with t == s are answered 0 without any search.
        same = targets.pop(s, None)
        if same is not None:
            for i in same:
                ans[i] = 0
        if not targets:
            continue
        if not adj[s]:
            continue  # nothing reachable from s; the rest stay -1

        mark += 1
        for t in targets:
            want[t] = mark
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        remaining = len(targets)
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if want[u] == mark:
                for i in targets[u]:
                    ans[i] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

    _write(out_path, out_dir, ans)


def _write(out_path, out_dir, ans):
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
