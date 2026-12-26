class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        directions = [(0,1), (1,0), (0,-1), (-1,0)]

        ROWS = len(grid)
        COLS = len(grid[0])

        def getPerimenter(i,j):
            if grid[i][j] == 0:
                return 0

            res = 0
            for d in directions:
                inext, jnext = i + d[0], j + d[1]
                if inext < 0 or jnext < 0 or inext == ROWS or jnext == COLS or grid[inext][jnext] == 0:
                    res += 1
            return res

        res = 0
        for i in range(ROWS):
            for j in range(COLS):
                res += getPerimenter(i,j)

        return res
            

            