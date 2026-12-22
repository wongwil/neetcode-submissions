"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def construct(n, r, c):
            matching = True
            for i in range(n):
                for j in range(n):
                    if grid[i+r][j+c] != grid[r][c]:
                        matching = False

            if matching:
                return Node(isLeaf=True, val=grid[r][c] == 1)

            node = Node()
            node.topLeft = construct(n // 2, r, c)
            node.topRight = construct(n // 2, r, c + n // 2)
            node.bottomLeft = construct(n // 2, r + n // 2, c)
            node.bottomRight = construct(n // 2, r + n // 2, c + n // 2)
            return node

        return construct(len(grid), 0, 0)