class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0

        subres = 0
        res = float("Inf")
        for r in range(len(nums)):
            subres += nums[r]

            while subres >= target:
                res = min(res, r - l + 1)
                subres -= nums[l]
                l += 1

        return res if res != float("Inf") else 0