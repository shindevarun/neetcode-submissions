# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# You need to just do inorder traversal of the BST since inorder of BST will organize nodes in ascending order
# due to BST property. kth smallest in ascending list is just list[k-1]
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []

        def inOrder(curr):
            if not curr:
                return

            inOrder(curr.left)
            res.append(curr.val) # in order: visit left first, then mark curr, then visit right
            inOrder(curr.right)

        inOrder(root)
        return res[k-1]

        