class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i : [] for i in range(n)}
        for u,v in edges:
            adj[v].append(u)
            adj[u].append(v)  

        count = 0
        visited = set()

        def dfs(node):
            for nei in adj[node]:
                if nei not in visited:
                    visited.add(nei)
                    dfs(nei)
            
        for node in range(n):
            if node not in visited:
                visited.add(node)
                dfs(node)
                count += 1
        
        return count