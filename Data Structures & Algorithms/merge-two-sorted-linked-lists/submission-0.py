# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        p1 = list1
        p2 = list2

        head = p2 if min(p1.val, p2.val) == p2.val else p1
        curr_node = head

        while p1 and p2:
            if min(p1.val, p2.val) == p2.val:
                p2 = p2.next
                curr_node.next = p2
            else:
                p1 = p1.next
                curr_node.next = p1
            curr_node = curr_node.next
        return head
