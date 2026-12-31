class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        # 1) standard kadane => find largest subarray
        globMax = nums[0] # non empty subarray, so just set some random subarray
        curMax = 0
        for n in nums:
            curMax = max(n, curMax + n)
            globMax = max(globMax, curMax)

        # 2) find minimum subarray kadane
        globMin = nums[0] 
        curMin = 0
        for n in nums:
            curMin = min(n, curMin + n)
            globMin = min(globMin, curMin)

        # 3) total - minkadane gives a potential wrapped array. 
        # edge case: this only works if not all numbers are negative
        if all(i < 0 for i in nums):
            return globMax
        else:
            return max(globMax, sum(nums) - globMin)