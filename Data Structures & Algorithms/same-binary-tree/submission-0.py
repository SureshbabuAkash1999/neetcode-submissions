class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        return self.isSameHelper(p=p, q=q)
    def isSameHelper(self, p, q):
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        if p.val!=q.val:
            return False
        left = self.isSameHelper(p=p.left, q=q.left)
        right = self.isSameHelper(p=p.right, q=q.right)
        return left and right