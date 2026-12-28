# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head
        start = head
        sol = ListNode()
        sol2 = sol
        while curr:
            count = 0
            while curr and count < k - 1:
                count += 1
                curr = curr.next
            checkpoint = curr.next if curr and curr.next else None
            if curr:
                curr.next = None
            if count == k - 1 and curr:
                sol.next = self.reverse(start)
            else:
                sol.next = start
            start = checkpoint
            curr = start
            while sol and sol.next:
                sol = sol.next
        return sol2.next
    
    def reverse(self, head: Optional[ListNode]):
        prev = None
        curr = head
        while curr:
            next_node  = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        return prev

        