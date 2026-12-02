from collections import deque, defaultdict
class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        # code here
        V = len(graph)
        color = [-1] * V

        for node in range(V):
            if color[node] == -1:
                color[node] = 0
                q = deque([node])
                while q:
                    node = q.popleft()
                    for adjNode in graph[node]:
                        if color[adjNode] == -1:
                            q.append(adjNode)
                            color[adjNode] = 1 - color[node]
                        elif color[adjNode] == color[node]:
                            return False
        return True
