# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        self.res = [] 

        def dfs_(head):
            if not head: 
                return None
            dfs_(head.left)
            self.res.append(head.val)
            dfs_(head.right)
        dfs_(root)
        
        return self.res[k-1]
