# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.dfs = [] 
        self.res = 0 

        def dfs_(head , prev_max): 
            if not head:
                return None
            
            if head.val >= prev_max: 
                self.res += 1 
                prev_max = head.val
    
            dfs_(head.left , prev_max)
            dfs_(head.right, prev_max)
        
        dfs_(root ,root.val)
        return self.res
