class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # Base case: Found the empty spot, return the new node
        if not root:
            return TreeNode(val)
        
        # If val is greater, insert it into the right subtree
        if val > root.val:
            root.right = self.insertIntoBST(root.right, val)
        # If val is smaller, insert it into the left subtree
        else:
            root.left = self.insertIntoBST(root.left, val)
            
        # Return the unchanged current node back up the chain
        return root