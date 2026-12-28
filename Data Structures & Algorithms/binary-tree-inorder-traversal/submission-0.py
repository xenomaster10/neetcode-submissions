# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        sol = []

        def dfs(node):
            count = 0
            if not node:
                return
            
            dfs(node.left)
            sol.append(node.val)
            count += 1
            dfs(node.right)        
        
        dfs(root)   
        print(count)             
        return sol
