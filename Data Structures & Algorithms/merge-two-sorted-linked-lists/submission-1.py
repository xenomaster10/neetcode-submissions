# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:  # If list1 is empty, return list2
            return list2
        if not list2:  # If list2 is empty, return list1
            return list1
        p1 = list1
        p2 = list2

        if min(p1.val, p2.val) == p2.val:
            head = p2
            p2 = p2.next
        else:
            head = p1
            p1 = p1.next
        curr_node = head

        while p1 and p2:
            if min(p1.val, p2.val) == p2.val:
                curr_node.next = p2
                p2 = p2.next
            else:
                curr_node.next = p1
                p1 = p1.next
            curr_node = curr_node.next
        if p1:
            curr_node.next = p1
        if p2:
            curr_node.next = p2
        return head
