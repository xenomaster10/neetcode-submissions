# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None
        curr = slow.next
        slow.next = None

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        rev = prev
        curr = head
        while rev and curr:
            print(curr.val, rev.val)
            next_node = curr.next
            rev_next = rev.next

            curr.next = rev
            rev.next = next_node

            curr = next_node
            rev = rev_next
