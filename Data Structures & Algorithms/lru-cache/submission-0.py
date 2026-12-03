class Node:
    def __init__(self, key = 0, val=0):
        self.key = key
        self.previous = None
        self.next = None
        self.val = val

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.current_capacity = 0
        self.head = None
        self.tail = None
        self.dummy_first = Node()
        self.dummy_last = Node()
        self.head = self.dummy_first
        self.tail = self.dummy_last
        self.head.next = self.tail
        self.tail.previous = self.head
        self.cache = {}
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        if self.head.next == self.cache[key]:
            return self.cache[key].val
        self.cache[key].previous.next = self.cache[key].next
        self.cache[key].next.previous = self.cache[key].previous
        first_node = self.head.next
        self.cache[key].next = first_node
        self.cache[key].previous = self.head
        self.head.next = self.cache[key]
        first_node.previous = self.cache[key]
        return self.cache[key].val
    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            if self.current_capacity>=self.capacity:
                node_key = self.tail.previous.key
                node_to_delete = self.tail.previous
                del self.cache[node_key]
                self.current_capacity-=1
                next_node = self.tail.previous.previous
                next_node.next = self.tail
                self.tail.previous = next_node
                new_node = Node(key=key, val=value)
                self.cache[key] = new_node
                first_node = self.head.next
                self.head.next = new_node
                new_node.previous = self.head
                first_node.previous = new_node
                new_node.next = first_node
                self.current_capacity+=1
            else:
                new_node = Node(key=key, val=value)
                self.cache[key] = new_node
                first_node = self.head.next
                self.head.next = new_node
                new_node.previous = self.head
                first_node.previous = new_node
                new_node.next = first_node
                self.current_capacity+=1
        else:
            self.cache[key].val= value
            new_node = self.cache[key]
            if new_node == self.head.next:
                pass
            self.cache[key].previous.next = self.cache[key].next
            self.cache[key].next.previous = self.cache[key].previous
            first_node = self.head.next
            self.cache[key].next = first_node
            self.cache[key].previous = self.head
            self.head.next = self.cache[key]
            first_node.previous = self.cache[key]                
