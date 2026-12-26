from collections import deque
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class Solution:
    # def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
    #     oldToNew = {}
    #     def dfs(node):
    #         if node in oldToNew:
    #             return oldToNew[node]
    #         copy = Node(node.val)
    #         oldToNew[node] = copy
    #         for neigh in node.neighbors:
    #             copy.neighbors.append(dfs(neigh))
    #         return copy
    #     if node:
    #         return dfs(node)
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node:
            oldToNew = {node:Node(node.val)}
            queue = deque([node])
            while queue:
                curr = queue.popleft()
                for neighbor in curr.neighbors:
                    if neighbor not in oldToNew:
                        oldToNew[neighbor] = Node(neighbor.val)
                        queue.append(neighbor)
                    oldToNew[curr].neighbors.append(oldToNew[neighbor])
        if node:
            return oldToNew[node]