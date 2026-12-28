# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        depth = 0

        def dfs(node, curr_depth, depth):
            if not node:
                return 0
            depth = max(curr_depth, depth)
            dfs(node.left, curr_depth + 1)
            dfs(node.right, curr_depth + 1)

        dfs(root,0,depth)

        return depth

            