import heapq

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        g = [[] for _ in range(n)]
        edges = []
        for u in range(n):
            for v, w in adj[u]:
                if u <= v:
                    eid = len(edges)
                    edges.append((u, v, w))
                    g[u].append((v, w, eid))
                    if u != v:
                        g[v].append((u, w, eid))
        INF = float('inf')
        best = INF
        for eid, (u, v, w) in enumerate(edges):
            if u == v:
                best = min(best, w)
                continue
            dist = [INF] * n
            dist[u] = 0
            pq = [(0, u)]
            while pq:
                d, x = heapq.heappop(pq)
                if d > dist[x]:
                    continue
                if x == v or d + w >= best:
                    break
                for y, c, i in g[x]:
                    if i != eid and d + c < dist[y]:
                        dist[y] = d + c
                        heapq.heappush(pq, (d + c, y))
            if dist[v] < INF:
                best = min(best, dist[v] + w)
        return best
