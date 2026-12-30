class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        dp = {}
        def dfs(i, j):
            if (i,j) in dp:
                return dp[(i,j)]
            if i == j:
                return 0

            dp[(i,j)] = max(piles[i] - dfs(i+1, j), piles[j] - dfs(i, j-1))
            return dp[(i,j)]

        result = dfs(0, len(piles) - 1)

        return result > 0