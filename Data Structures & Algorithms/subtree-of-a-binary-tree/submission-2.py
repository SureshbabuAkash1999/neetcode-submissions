class Solution:
    def __init__(self):
        self.is_subtree = False
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None:
            return False
        if root.val == subRoot.val and self.is_subtree is False:
            self.is_subtree = self.same_trees(root=root, subroot=subRoot)
        if self.is_subtree == True:
            return True
        self.isSubtree(root=root.left, subRoot=subRoot)
        self.isSubtree(root=root.right, subRoot=subRoot)
        return self.is_subtree

    def same_trees(self, root, subroot):
        if root is None and subroot is None:
            return True
        if root is None or subroot is None:
            return False
        if root.val != subroot.val:
            return False
        left = self.same_trees(root=root.left, subroot=subroot.left)
        right = self.same_trees(root=root.right, subroot=subroot.right)
        return left and right
