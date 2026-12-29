class Solution:
    def numSquares(self, n: int) -> int:
        # try smallest square until 1s
        dp = {}
        def dfs(remaining):

            if remaining in dp:
                return dp[remaining]
            if remaining == 0:
                return 0

            m = int(math.sqrt(remaining))

            res = float("Inf")
            for i in range(m, 0, -1):
                res = min(res, dfs(remaining - i*i) + 1)

            dp[remaining] = res
            return dp[remaining]

        return dfs(n)