# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, max_value, sol):
            if not node:
                return
            
            if node.val > max_value:
                sol+=1
                max_value = node.val
            
            dfs(node.left, max_value, sol)
            dfs(node.right, max_value, sol)

        dfs(root, root.val, 1)

        return sol

