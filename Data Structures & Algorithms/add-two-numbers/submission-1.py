# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        sol = ListNode()
        head = sol
        while l1 or l2 or carry:
            if l1:
                n1 = l1.val
            else:
                n1 = 0
            if l2:
                n2 = l2.val
            else:
                n2 = 0
                
            sol.val = (n1 + n2 + carry) % 10
            carry = (n1 + n2 + carry) // 10
            if not (l1 or l2 or carry):
                break
            new_node = ListNode()
            sol.next = new_node if (l1.next or l2.next or carry) else None
            sol = sol.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return head


