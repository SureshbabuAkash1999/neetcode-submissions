class Solution:
    def isValidBST(self, root: Optional[TreeNode], low=float("-inf"), high=float("inf")) -> bool:
        if root is None:
            return True   
        if not low<root.val<high:
            return False
        left = self.isValidBST(root=root.left, low=low, high=root.val)
        right = self.isValidBST(root=root.right, low=root.val, high=high)
        return left and right