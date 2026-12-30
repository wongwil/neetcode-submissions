class Solution:
    def integerBreak(self, n: int) -> int:
        dp = {}

        # original number has to be split once
        def dfs(remaining):
            if remaining in dp:
                return dp[remaining]

            if remaining == 0:
                return 1
            startValue = remaining if remaining != n else remaining -1
            res = 1
            for i in range(startValue, 1, -1):
                res = max(res, dfs(remaining - i) * i)

            dp[remaining] = res
            return dp[remaining]

        return dfs(n)