class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        # find subset A such that it's as close as the half of sum(stones) as possible

        dp = {}
        def dfs(i, remaining):
            if remaining == 0 or i == len(stones):
                return 0

            if (i, remaining) in dp:
                return dp[(i, remaining)]

            res = dfs(i+1, remaining) # skip

            # take
            if stones[i] <= remaining:
                res = max(res, stones[i] + dfs(i+1, remaining - stones[i]))

            dp[(i, remaining)] = res
            return dp[(i, remaining)]

        target = sum(stones) // 2
        sumA = dfs(0, target)
        sumB = sum(stones) - sumA

        return sumB - sumA
