class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        next_head = head
        if not head.next:
            return head
        if head.next:
            next_head = self.reverseList(head = head.next)
            head.next.next = head
        head.next = None
        return next_head