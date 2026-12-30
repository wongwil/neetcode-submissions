class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        directions = [(0,1), (1,0)]

        visiting = set()

        ROWS = len(obstacleGrid)
        COLS = len(obstacleGrid[0])

        for i in range(ROWS):
            for j in range(COLS):
                if obstacleGrid[i][j] == 1:
                    visiting.add((i,j))

        dp = {}
        def dfs(i, j):
            if (i,j) in dp:
                return dp[(i,j)]

            if i < 0 or j < 0 or i == ROWS or j == COLS or (i,j) in visiting:
                return 0

            if i == ROWS - 1 and j == COLS - 1:
                return 1

            res = 0

            visiting.add((i,j))
            for d in directions:
                nexti, nextj = i + d[0], j + d[1]
                res += dfs(nexti, nextj)

            visiting.remove((i,j))

            dp[(i,j)] = res
            return res

        return dfs(0,0)
