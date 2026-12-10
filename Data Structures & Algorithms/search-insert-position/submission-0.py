class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) # 
        

        while l < r:
            m = (r - l) // 2 + l

            if nums[m] < target:
                l = m+1
            else:
                r = m

        return l