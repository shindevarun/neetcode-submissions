# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# You can just encode it using Preorder. Do preorder traversal and whenever you reach a
# null (base case), append "N" as the val. So then when deserializing, you can do the same dfs
# where at base case (when you encounter a "N"), return Null. else just create a new treenode with
# the current value. then run dfs on the newNode.left and then newNode.right.
# keep a global var i for deserialize that tracks the serialized input index. increment it on every
# iteration of dfs (both for base case and new node)
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []

        def preorder(curr):
            if not curr:
                res.append("N")
                return 
            
            res.append(str(curr.val))
            preorder(curr.left)
            preorder(curr.right)

        preorder(root)
        return ",".join(res)


    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        vals = data.split(",")
        self.i = 0

        def dfs():
            if vals[self.i] == "N":
                self.i += 1
                return None

            currNode = TreeNode(int(vals[self.i]))
            self.i += 1

            currNode.left = dfs()
            currNode.right = dfs()

            return currNode

        return dfs()
