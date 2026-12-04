from collections import deque
class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        indegree = [0] * n 
        order = set()
        
        for node in range(n):
            for adjNode in adj[node]:
                indegree[adjNode] += 1
        
        
        levelq = deque([node for node in range(n) if indegree[node] == 0 ])
        
        while levelq:
            node = levelq.popleft()
            order.add(node)
            
            for adjNode in adj[node]:
                indegree[adjNode] -= 1
                if indegree[adjNode] == 0:
                    levelq.append(adjNode)
        
        return len(order) != n
