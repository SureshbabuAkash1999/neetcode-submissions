
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverse_list(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        previous = None
        current = head
        for _ in range(k):
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        return previous

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        current_count = 0
        current_head = head

        dummy = ListNode()
        dummy.next = head
        current_node = head
        previous_group_tail = dummy

        while True:
            while current_count < k and current_node is not None:
                current_node = current_node.next
                current_count += 1

            if current_count == k:
                current_count = 0

                current_tail = current_head
                current_head = self.reverse_list(current_head, k)

                previous_group_tail.next = current_head
                current_tail.next = current_node

                previous_group_tail = current_tail
                current_head = current_node

            else:
                break
        return dummy.next
