# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# completely cooked problem. still barely understand it. watch greg hogg's explanation to understand again. super
# difficult to come up with a solution to this problem. should be very hard, not medium
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.preorder_index = 0
        in_order_index_hm = {val:idx for idx, val in enumerate(inorder)}

        def arr_to_tree(l, r):
            if l > r :
                return None

            root_val = preorder[self.preorder_index]
            self.preorder_index += 1
            root = TreeNode(root_val)

            root.left = arr_to_tree(l, in_order_index_hm[root_val] - 1)
            root.right = arr_to_tree(in_order_index_hm[root_val] + 1, r)

            return root

        return arr_to_tree(0, len(preorder) - 1)
