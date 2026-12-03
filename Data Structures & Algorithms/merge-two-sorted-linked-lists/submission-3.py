class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        left  = list1
        right = list2
        if left is None:
            return right
        if right is None:
            return left
        if left.val<right.val:
            left.next = self.mergeTwoLists(list1=left.next, list2=right)
            return left
        else:
            right.next = self.mergeTwoLists(list1=left, list2=right.next)
            return right