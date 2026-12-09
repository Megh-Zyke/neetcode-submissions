# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def bfs_encoding(root: Optional[TreeNode]) -> list[Optional[int]]:
            order: list[Optional[int]] = []
            queue = deque([root])

            while queue:
                node = queue.popleft()
                if node is None:
                    order.append(None)
                    continue
                order.append(node.val)
                queue.append(node.left)
                queue.append(node.right)

            return order

        return bfs_encoding(p) == bfs_encoding(q)