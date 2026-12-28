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

        left = self.buildTree(preorder[:find(inorder, inorder[:find(inorder,root)])], inorder[:find(inorder,root)])
        right = self.buildTree(preorder[find(inorder, inorder[:find(inorder,root)]):], inorder[find(inorder,root):])
        node = TreeNode(root, left, right)

        return root