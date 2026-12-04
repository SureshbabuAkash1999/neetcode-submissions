class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val>q.val:
            p,q = q,p
        return(self.helper(root=root, p=p, q=q))
    def helper(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if root.val == p.val:
            return root
        if root.val == q.val:
            return root
        if p.val<root.val<q.val:
            return root
        if p.val<root.val and q.val<root.val:
            root = root.left
        if p.val>root.val and q.val>root.val:
            root = root.right
        return (self.helper(root=root, p=p, q=q))