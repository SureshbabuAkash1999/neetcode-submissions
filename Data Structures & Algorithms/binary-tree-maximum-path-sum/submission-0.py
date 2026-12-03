class Solution:
    def __init__(self):
        self.sum=0
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_path_sum = root.val
        self.PathSum(root=root)
        return self.max_path_sum
    def PathSum(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        left = self.PathSum(root=root.left)
        right = self.PathSum(root=root.right)
        if left<0:
            left=0
        if right<0:
            right=0
        sum = root.val+max(left, right)
        self.max_path_sum = max(self.max_path_sum, left+right+root.val)
        return sum

