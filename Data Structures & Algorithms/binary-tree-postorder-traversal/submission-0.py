# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        sol = []

        def dfs(node):
            if not node:
                return
            dfs(node.right)
            dfs(node.left)
            sol.append(node.val)

        dfs(root)
        return sol