class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        dp = {}
        def dfs(i, currTotal):
            if i == len(nums):
                return currTotal

            if (i, currTotal) in dp:
                return dp[(i, currTotal)]

            # skip
            dp[(i, currTotal)] = dfs(i+1, currTotal)

            # take
            dp[(i, currTotal)] += dfs(i+1, currTotal^nums[i])

            return dp[(i, currTotal)]

        return dfs(0, 0)