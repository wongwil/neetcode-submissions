class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        nums.sort()

        dp = {}
        def dfs(remaining):
            if remaining in dp:
                return dp[remaining]
            if remaining == 0:
                return 1
            
            res = 0
            for num in nums:
                if remaining - num < 0:
                    break # fast breaks for reducing search space

                res += dfs(remaining - num)

            dp[remaining] = res
            return dp[remaining]
        return dfs(target)

