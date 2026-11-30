class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        MOD = 10**9 + 7
        n = len(adj)
        indeg = [0] * n
        for x in range(n):
            for y in adj[x]:
                indeg[y] += 1
        order = []
        stack = [i for i in range(n) if indeg[i] == 0]
        while stack:
            x = stack.pop()
            order.append(x)
            for y in adj[x]:
                indeg[y] -= 1
                if indeg[y] == 0:
                    stack.append(y)
        ways = [0] * n
        ways[u] = 1
        for x in order:
            if ways[x]:
                for y in adj[x]:
                    ways[y] = (ways[y] + ways[x]) % MOD
        return ways[v]
