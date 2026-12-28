"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""
import copy

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if not head:
            return None
            
        curr = head
        node_index = {}
        stack = []
        i = 0

        while curr:
            node_index[curr] = i
            stack.append(Node(curr.val))
            curr = curr.next
            i += 1
        
        curr = head
        for i, node in enumerate(stack):
            node.next = stack[i + 1] if curr.next else None
            node.random = stack[node_index[curr.random]] if curr.random else None
            curr = curr.next

        return stack[0]

        