class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        last_node = head
        counter = 0
        if not head or not head.next:
            return
        while last_node:
            counter+=1
            last_node = last_node.next
        right_half = counter//2
        left_half = counter - right_half
        last_node = head
        for _ in range(left_half-1):
            last_node = last_node.next
        right = last_node.next
        last_node.next = None
        left = head
        previous_node = None
        current_node = right
        while current_node:
            next_node = current_node.next
            current_node.next = previous_node
            previous_node = current_node
            current_node = next_node
        right = previous_node
        while left is not None and right is not None:
            temp_left = left.next
            temp_right = right.next
            left.next = right
            right.next = temp_left
            left = temp_left
            right = temp_right