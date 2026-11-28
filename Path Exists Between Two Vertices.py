from collections import deque

class Solution:
    def checkPath(self, adj: list[list[int]], u: int, v: int) -> bool:
        seen = [False] * len(adj)
        seen[u] = True
        q = deque([u])
        while q:
            x = q.popleft()
            if x == v:
                return True
            for y in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    q.append(y)
        return False
