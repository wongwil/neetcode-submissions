class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            for j in range(i+1, len(nums)):
                if j > (i+1) and nums[j] == nums[j-1]:
                    continue

                l = j+1
                r = len(nums) - 1

                while l < r:
                    intermediate = nums[i] + nums[j] + nums[l] + nums[r]
                    if intermediate == target:
                        res.append([nums[i], nums[j], nums[l], nums[r]])
                        l += 1
                        r -= 1

                        # move inward as long it's the same number
                        while l < r and nums[l] == nums[l-1]:
                            l += 1
                        
                        while l < r and nums[r] == nums[r+1]:
                            r -= 1

                    elif intermediate > target:
                        r -= 1
                    else:
                        l += 1

        return res