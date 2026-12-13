"""Exact MST weight (or -1) for up to 50k vertices / 100k edges.

Fast path: one bulk int parse of the whole file, edges built as
(weight, u, v) tuples with strided slices so Timsort orders them in C,
then Kruskal with an iterative path-halving union-find. Weights are
Python ints throughout, so 2^62-scale weights and answers past 2^63
stay exact. Early exit the moment the tree spans.

Revision pass: the header is four ints (n, m, then edge triples start),
so the strided slices below start at offsets 2, 3, 4 — re-verified
against the kit examples, including the disconnected case (-1) and
the single-vertex case (0, handled by skipping Kruskal entirely).
"""
import os


def solve() -> None:
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as fh:
        nums = list(map(int, fh.read().split()))
    n = nums[0]
    total = 0
    taken = 0
    if n > 1:
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        # (weight, u, v) tuples: Timsort compares weight first, in C.
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        need = n - 1
        for w, u, v in edges:
            ru = find(u)
            rv = find(v)
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        if taken != need:
            total = -1
    with open('/output/' + name[:-2] + 'out', 'w') as fh:
        fh.write(str(total) + '\n')


solve()
