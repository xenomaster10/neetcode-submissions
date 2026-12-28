class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # 1. Handle empty tree edge case
        if not root:
            return []
            
        sol = []
        deq = deque([root])
        
        while deq:
            # How many nodes are currently in this horizontal level?
            level_size = len(deq)
            
            # 2. Process ONLY the nodes in the current level
            for i in range(level_size):
                # 3. popleft() keeps it a Queue (FIFO)
                curr = deq.popleft() 
                
                # If we are at the very last node in this level's loop, save its value
                if i == level_size - 1:
                    sol.append(curr.val) # 4. Save .val, not the node itself
                
                if curr.left:
                    deq.append(curr.left)
                if curr.right:
                    deq.append(curr.right)
                    
        return sol