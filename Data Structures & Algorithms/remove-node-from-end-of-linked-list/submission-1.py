# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        i = 0
        curr = head
        while curr:
            curr = curr.next
            i += 1

        print(i)
        if not head.next:
            return head.next          
        curr = head
        for i in range(i-n -1):
            curr = curr.next
        curr.next = curr.next.next
        return head
        