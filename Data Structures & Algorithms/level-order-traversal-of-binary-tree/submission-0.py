class Solution:
    from collections import deque
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        level = self.deque()
        result = []
        if root is None:
            return []
        level.append(root)
        while len(level)>0:
            current = []
            for _ in range(len(level)):
                node = level.popleft()
                current.append(node.val)
                if node.left:
                    level.append(node.left)
                if node.right:
                    level.append(node.right)
            result.append(current)
        return result