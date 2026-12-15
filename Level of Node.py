from collections import deque

class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        dist = [-1] * len(adj)
        dist[0] = 0
        q = deque([0])
        while q:
            u = q.popleft()
            if u == x:
                return dist[u]
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        return -1
