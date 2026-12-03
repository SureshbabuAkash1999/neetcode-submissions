# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        self.serialized = ""
        self.serialize_helper(root)
        return self.serialized
    # Encodes a tree to a single string.
    def serialize_helper(self, root: Optional[TreeNode]):
        if root is None:
            self.serialized+=f"N,"
            return
        self.serialized+=f"{root.val},"
        self.serialize_helper(root=root.left)
        self.serialize_helper(root=root.right)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        self.index = 0
        data = data.split(",")
        data.pop()
        return self.deseralize_helper(data)
    def deseralize_helper(self, data:str):
        if self.index>=len(data):
            return
        if data[self.index] == "N":
            self.index+=1
            return None
        base = TreeNode(int(data[self.index]))
        self.index+=1
        base.left = self.deseralize_helper(data=data)
        base.right = self.deseralize_helper(data=data)
        return base