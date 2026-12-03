# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        current = dummy
        carry = 0
        sum = 0
        last_node_1 = l1
        last_node_2 = l2
        while last_node_1 is not None or last_node_2 is not None or carry:
            if not last_node_1:
                value1 = 0
            else:
                value1 = last_node_1.val
                last_node_1 = last_node_1.next
            if not last_node_2:
                value2 = 0
            else:
                value2 = last_node_2.val
                last_node_2 = last_node_2.next
            sum = value1+value2+carry
            carry = sum//10
            sum = sum%10
            current.next = ListNode(sum)
            current = current.next
        return dummy.next