class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# class Solution:
#     def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
#         left = list1
#         right = list2
#         dummy = ListNode()
#         current = dummy
#         while left is not None and right is not None:
#             if left.val<right.val:
#                 current.next = left
#                 left = left.next
#             else:
#                 current.next = right
#                 right = right.next
#             current = current.next
#         if left is not None:
#             current.next = left
#         else:
#             current.next = right
#         return dummy.next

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