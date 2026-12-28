class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, max_value):
            if not node:
                return 0
            
            # Start with 0 for this specific node
            sol = 0 
            
            if node.val >= max_value:
                sol += 1  # Count this node
                max_value = node.val # Update max_value for the children
            
            # Add the results of the left and right children to our total
            sol += dfs(node.left, max_value)
            sol += dfs(node.right, max_value)
            
            # Return the total sum back up the chain
            return sol

        return dfs(root, root.val)