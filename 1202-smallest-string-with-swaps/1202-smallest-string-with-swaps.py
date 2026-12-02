from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])  # Path compression
            return parent[x]

        def union(x: int, y: int) -> None:
            rx, ry = find(x), find(y)
            if rx != ry:
                parent[rx] = ry

        # 1. Build connected components
        for a, b in pairs:
            union(a, b)

        # 2. Group indices and characters by root
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        # 3. Sort characters within each component and place them back
        res = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return "".join(res)