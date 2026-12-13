class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def canSplit(target):
            splits = 1
            currSum = 0

            for n in nums:
                if currSum + n <= target:
                    currSum += n
                else:
                    currSum = n
                    splits += 1

            return splits <= k

        
        l = max(nums)
        r = sum(nums)

        while l < r:
            m = (r-l) // 2 + l


            if canSplit(m):
                r = m
            else:
                l = m + 1

        return l