class Solution:
    def __init__(self):
        self.max_depth = 0
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        left = self.maxDepth(root=root.left)
        right = self.maxDepth(root=root.right)
        return 1+max(left, right)