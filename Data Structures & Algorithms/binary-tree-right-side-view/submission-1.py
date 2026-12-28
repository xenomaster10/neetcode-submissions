# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        sol = []
        if not root:
            return sol
        node = root
        while node.right:
            sol.append(node.val)
            node = node.right
        sol.append(node.val)
        return sol