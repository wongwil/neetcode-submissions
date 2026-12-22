# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node:
                return 0, 0

            takeleft, skipleft = dfs(node.left)
            takeright, skipright = dfs(node.right)

            take = node.val + skipleft + skipright
            skip = max(takeleft, skipleft) + max(takeright, skipright)         

            return take, skip

        return max(dfs(root))