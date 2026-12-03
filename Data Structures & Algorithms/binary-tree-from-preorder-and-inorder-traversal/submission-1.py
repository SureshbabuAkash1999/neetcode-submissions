# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.preorder = preorder
        self.preidx = 0
        self.inorder_map = {}
        for i in range(len(inorder)):
            self.inorder_map[inorder[i]] = i
        root = self.build(start=0, end=len(inorder)-1)
        return root
    def build(self, start, end):
        if start>end:
            return None
        root = TreeNode(val=self.preorder[self.preidx])
        self.preidx+=1
        mid = self.inorder_map[root.val]
        left =self.build(start=start, end=mid-1)
        root.left=left
        right=self.build(start=mid+1, end=end)
        root.right=right
        return root