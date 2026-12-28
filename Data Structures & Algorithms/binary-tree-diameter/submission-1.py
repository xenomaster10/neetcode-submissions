# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        a,b=0,0
        if root.left:
            a = 1
        if root.right:
            b = 1
        return self.diameterOfBinaryTree(root.left) + self.diameterOfBinaryTree(root.right) +a+b
        