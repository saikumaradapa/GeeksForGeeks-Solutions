from heapq import heappush, heappop, heapify
from collections import defaultdict
class Solution:
    def primMST(self, graph: list[list[list[int]]]) -> int:

        V = len(graph)

        mst_sum = 0 
        heap = [(0, 0)] # (cost, node)
        heapify(heap)
        visited = [False] * V 

        while heap:
            cost, node = heappop(heap)
            if not visited[node]:
                visited[node] = True
                mst_sum += cost

                for adjNode, adjWt in graph[node]:
                    heappush(heap, (adjWt, adjNode))
        return mst_sum
