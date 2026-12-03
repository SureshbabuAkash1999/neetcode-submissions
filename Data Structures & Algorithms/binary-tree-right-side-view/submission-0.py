from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        if root is None:
            return []
        level_nodes = deque([root])
        while len(level_nodes)>0:
            length = len(level_nodes)-1
            for i in range(len(level_nodes)):
                node = level_nodes.popleft()
                if node.left:
                    level_nodes.append(node.left)
                if node.right:
                    level_nodes.append(node.right)
                if i == length:
                    result.append(node.val)
        return result