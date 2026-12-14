class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        g = [[] for _ in range(n + 1)]
        rg = [[] for _ in range(n + 1)]
        for u, v in gates:
            g[u].append(v)
            rg[v].append(u)

        visited = [False] * (n + 1)
        last = 1
        for s in range(1, n + 1):
            if visited[s]:
                continue
            visited[s] = True
            stack = [(s, 0)]
            while stack:
                x, i = stack.pop()
                if i < len(rg[x]):
                    stack.append((x, i + 1))
                    y = rg[x][i]
                    if not visited[y]:
                        visited[y] = True
                        stack.append((y, 0))
                else:
                    last = x

        def reach(start, graph):
            seen = [False] * (n + 1)
            seen[start] = True
            stack = [start]
            while stack:
                x = stack.pop()
                for y in graph[x]:
                    if not seen[y]:
                        seen[y] = True
                        stack.append(y)
            return seen

        back = reach(last, rg)
        if sum(back) != n:
            return 0
        fwd = reach(last, g)
        return sum(1 for i in range(1, n + 1) if back[i] and fwd[i])
