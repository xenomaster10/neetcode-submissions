"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return []
        root = Node(node.val)
        queue = deque([root])
        while queue:
            curr = queue.popleft()
            for neighbor in curr.neighbors:
                newNode = Node(neighbor.val, neighbor.neighbours)
                curr.append(newNode)
                curr.neighbours.append(newNode)
        return root
            