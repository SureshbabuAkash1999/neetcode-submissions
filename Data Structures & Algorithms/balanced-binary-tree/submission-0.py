class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.is_balanced = self.isBalanced_helper(root=root)
        if self.is_balanced==-1:
            return False
        else:
            return True
    def isBalanced_helper(self, root):
        if root is None:
            return 0
        left_height = self.isBalanced_helper(root=root.left)
        right_height = self.isBalanced_helper(root=root.right)
        if left_height==-1 or right_height==-1:
            return -1
        if abs(right_height-left_height)>1:
            return -1
        return 1+max(left_height, right_height)