# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        path_p, path_q = [], []
        curr = root

        while curr and curr.val != p.val:
            path_p.append(curr)
            if p.val > curr.val:
                curr = curr.right
            else:
                curr = curr.left
        path_p.append(curr)
        
        curr = root
        while curr and curr.val != q.val:
            path_q.append(curr)
            if q.val > curr.val:
                curr = curr.right
            else:
                curr = curr.left
        path_q.append(curr)


        i = 0
        for i in range(min(len(path_p), len(path_q))):
            print(path_p[i].val,path_q[i].val)
            if path_p[i] != path_q[i]:
                return path_p[i-1]
        return path_p[i]
        


