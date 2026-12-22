# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # recursion: cooldown true / false

        dp = {}
        def dfs(node, cooldown):
            if (node,cooldown) in dp:
                return dp[(node,cooldown)]
            if not node:
                return 0

            if cooldown:
                dp[(node,cooldown)] = dfs(node.left, False) + dfs(node.right, False)
            else:
                dp[(node,cooldown)] = max(node.val + dfs(node.left, True) + dfs(node.right, True), dfs(node.left, False) + dfs(node.right, False))

            return dp[(node,cooldown)]

        return dfs(root, False)