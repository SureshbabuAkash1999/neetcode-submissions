class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        reference = {None: None}
        last_node = head
        if not last_node:
            return None
        while last_node:
            reference[last_node] = Node(last_node.val)
            last_node = last_node.next
        last_node = head
        while last_node:
            #next assignment
            node_copy = reference[last_node]
            original_next = last_node.next
            copy_next = reference[original_next]
            node_copy.next = copy_next
            # random storing
            original_random = last_node.random
            copy_random = reference[original_random]
            node_copy.random = copy_random
            last_node =last_node.next
        return reference[head]