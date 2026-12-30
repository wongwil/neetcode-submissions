class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        # subproblem: pick the smallest next possible way
        directions = [(1,0), (0,1)]
        ROWS = len(grid)
        COLS = len(grid[0])
        visiting = set()
        
        dp = {}
        dp[(ROWS-1, COLS-1)] = grid[ROWS-1][COLS-1]
        def dfs(i,j):
            if (i,j) in dp:
                return dp[(i,j)]

            if i == ROWS or j == COLS or (i,j) in visiting:
                return float("Inf")

            visiting.add((i,j))

            res = grid[i][j] + dfs(i+1, j)
            res = min(res, grid[i][j] + dfs(i, j+1))

            visiting.remove((i,j))

            dp[(i,j)] = res
            return dp[(i,j)]

        return dfs(0,0)