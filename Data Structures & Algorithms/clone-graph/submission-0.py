"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node:
            return None
        
        mapping = {}

        def dfs(node): 
            if node in mapping:
                return mapping[node]
            
            node_ = Node(node.val)
            mapping[node] = node_

            for n in node.neighbors:
                node_.neighbors.append(dfs(n))
            return node_
        return dfs(node)


        