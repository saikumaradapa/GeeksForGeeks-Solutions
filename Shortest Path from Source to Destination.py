from heapq import heappush, heappop

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        V = len(adj)
        INF = float('inf')
        dist = [INF] * (V + 1)
        dist[dest] = 0
        heap = [(0, dest)]
        while heap:
            d, u = heappop(heap)
            if d > dist[u]:
                continue
            for v, w in adj[u - 1]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heappush(heap, (d + w, v))

        if dist[src] == INF:
            return [-1]

        res = [src]
        node = src
        while node != dest:
            node = min(v for v, w in adj[node - 1] if w + dist[v] == dist[node])
            res.append(node)
        return res
