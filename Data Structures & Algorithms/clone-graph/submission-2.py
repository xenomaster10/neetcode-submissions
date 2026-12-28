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
            return
        root = Node(node.val)
        queue = deque([node])
        cloned = {node: root}
        while queue:
            u = queue.popleft()
            curr = cloned[u]
            for neighbor in u.neighbors:
                if neighbor not in cloned:
                    cloned[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)
                curr.neighbors.append(cloned[neighbor])
        return root