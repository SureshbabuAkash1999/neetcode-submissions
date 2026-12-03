class Solution:
    def goodNodes(self, root: TreeNode, max_node_value=float("-inf")) -> int:
        if root is None:
            return 0
        max_node_value = max(root.val, max_node_value)
        left_count = self.goodNodes(root.left, max_node_value)
        right_count = self.goodNodes(root.right, max_node_value)
        return 0+left_count+right_count if max_node_value!=root.val else 1+left_count+right_count
