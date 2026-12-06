class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        n = len(adj)
        res = [[] for _ in range(n)]
        for s in range(n):
            seen = [False] * n
            seen[s] = True
            stack = [s]
            while stack:
                x = stack.pop()
                for y in adj[x]:
                    if not seen[y]:
                        seen[y] = True
                        res[y].append(s)
                        stack.append(y)
        return res
