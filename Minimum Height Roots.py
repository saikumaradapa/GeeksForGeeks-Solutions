from collections import deque

class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        V = len(adj)
        if V == 1:
            return [0]

        degree = [len(adj[i]) for i in range(V)]
        q = deque(i for i in range(V) if degree[i] == 1)
        remaining = V

        while remaining > 2:
            size = len(q)
            remaining -= size
            for _ in range(size):
                leaf = q.popleft()
                for nb in adj[leaf]:
                    degree[nb] -= 1
                    if degree[nb] == 1:
                        q.append(nb)

        return list(q)
