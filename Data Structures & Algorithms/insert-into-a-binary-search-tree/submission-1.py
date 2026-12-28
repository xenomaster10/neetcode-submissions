# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        node_val = TreeNode(val)
        if not root:
            return node_val

        def dfs(node):
            if val > node.val:
                if node.right:
                    dfs(node.right)
                else:
                    node.right = node_val
                    return
            else:
                if node.left:
                    dfs(node.left)
                else:
                    node.left = node_val
                    return
        dfs(root)
        return root

            