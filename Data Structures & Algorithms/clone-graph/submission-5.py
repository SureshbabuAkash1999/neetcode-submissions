from collections import deque

class Solution:
    def cloneGraph(self, node):
        if not node:                                   # 1
            return None
        oldToNew = {node: Node(val=node.val)}
        queue = deque([node])
        while queue:
            curr = queue.popleft()                     # 2
            for neighbor in curr.neighbors:
                if neighbor not in oldToNew:           # 3
                    oldToNew[neighbor] = Node(val=neighbor.val)
                    queue.append(neighbor)
                oldToNew[curr].neighbors.append(oldToNew[neighbor])  # 4
        return oldToNew[node]   