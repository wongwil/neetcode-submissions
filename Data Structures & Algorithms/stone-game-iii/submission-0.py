class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        dp = {}
        n = len(stoneValue)
        def dfs(i):
            if i in dp:
                return dp[i]

            if i == n:
                return 0

            total = 0
            res = float("-Inf")
            for j in range(i, min(i+3, n)):
                total += stoneValue[j]
                res = max(res, total - dfs(j+1))

            dp[i] = res
            return res

        gameresult = dfs(0)

        if gameresult == 0:
            return "Tie"
        elif gameresult > 0:
            return "Alice"
        else:
            return "Bob"