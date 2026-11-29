from collections import deque

class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        dist = [-1] * len(adj)
        dist[u] = 0
        q = deque([u])
        while q:
            x = q.popleft()
            if x == v:
                return dist[x]
            for y in adj[x]:
                if dist[y] == -1:
                    dist[y] = dist[x] + 1
                    q.append(y)
        return -1
