from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverse_list(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        previous_node = None
        current_node = head
        for _ in range(k):
            next_node = current_node.next
            current_node.next = previous_node
            previous_node = current_node
            current_node = next_node
        return previous_node
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        previous_group_tail = dummy
        current_head = head
        current_node = head
        sublist_counter = 0
        while True:
            while sublist_counter<k and current_node is not None:
                current_node = current_node.next
                sublist_counter+=1
            if sublist_counter == k:
                sublist_counter=0
                current_tail = current_head
                current_head = self.reverse_list(head=current_head, k=k)
                previous_group_tail.next = current_head
                current_tail.next = current_node
                previous_group_tail = current_tail
                current_head = current_node
            else:
                break
        return dummy.next