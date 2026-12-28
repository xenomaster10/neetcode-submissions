# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder:
            return None
        root = preorder[0]

        left_index = inorder.index(root)

        left = self.buildTree(preorder[1: left_index + 1], inorder[:left_index + 1])
        right = self.buildTree(preorder[left_index + 1:], inorder[left_index + 1:])
        node = TreeNode(root, left, right)

        return node