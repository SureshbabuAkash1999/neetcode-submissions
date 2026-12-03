class Solution:
    def mergeRange(self, lists, left, right) -> Optional[ListNode]:
        if left == right:
            return lists[left]
        mid = (right+left)//2
        left_result = self.mergeRange(lists, left, mid)
        right_result = self.mergeRange(lists, mid+1, right)
        return self.mergeTwoLists(list1 = left_result, list2=right_result)
    def mergeTwoLists(self, list1, list2):
        left = list1
        right = list2
        dummy = ListNode()
        next_node = dummy
        while left is not None and right is not None:
            if left.val<=right.val:
                next_node.next = left
                left = left.next
                next_node = next_node.next
            else:
                next_node.next = right
                right = right.next
                next_node = next_node.next
        if left:
            next_node.next = left
        if right:
            next_node.next = right
        return dummy.next 
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        left = 0
        right = len(lists)-1
        return self.mergeRange(lists=lists, left=left, right=right)