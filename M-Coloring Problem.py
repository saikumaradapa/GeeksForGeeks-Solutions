class Solution:
    def graphColoring(self, adj, m):
        n = len(adj)
        color = [0] * n

        def solve(v):
            if v == n:
                return True
            for c in range(1, m + 1):
                if all(color[u] != c for u in adj[v]):
                    color[v] = c
                    if solve(v + 1):
                        return True
                    color[v] = 0
            return False

        return solve(0)
