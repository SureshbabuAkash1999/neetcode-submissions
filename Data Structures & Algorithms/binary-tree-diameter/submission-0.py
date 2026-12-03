class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0
        self.diameter_helper(root=root)
        return self.diameter
    def diameter_helper(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        left = self.diameter_helper(root=root.left)
        right = self.diameter_helper(root=root.right)
        self.diameter=max(self.diameter, left+right)
        return 1+max(left, right)