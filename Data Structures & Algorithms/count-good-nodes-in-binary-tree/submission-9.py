# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# DFS but just keep track of max value so far at every node
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.goodNodes = 0

        def dfs(curr, maxSoFar):
            if not curr:
                return

            if curr.val >= maxSoFar:
                self.goodNodes += 1

            maxSoFar = max(curr.val, maxSoFar)
            
            dfs(curr.left, maxSoFar)
            dfs(curr.right, maxSoFar)

        dfs(root, root.val)
        return self.goodNodes