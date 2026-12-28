# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        res = True

        def dfs(p, q):
            nonlocal res

            p_val = p.val if p else None
            q_val = q.val if q else None
            if p_val != q_val:
                res = False
            if p and q:
                dfs(p.left, q.left)
                dfs(p.right, q.right)

        dfs(p, q)
        return res
