class Solution:
    def __init__(self):
        self.counter = 0
        self.result = 0
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if self.counter>=k:
            return self.result
        if root is None:
            return None
        self.kthSmallest(root=root.left, k=k)
        self.counter+=1
        if self.counter == k:
            self.result = root.val
        self.kthSmallest(root=root.right, k=k)
        return self.result