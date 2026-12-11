class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        l = 0
        r = len(nums) - 1


        while l <= r:
            m = (r-l) // 2 + l

            if nums[m] == target:
                return True

            
            if nums[m] > nums[l]: # left part is sorted
                if nums[l] <= target and target <= nums[m]:
                    r = m
                else:
                    l = m + 1
            elif nums[m] < nums[l]: # right part is sorted
                if nums[m] <= target and target <= nums[r]:
                    l = m
                else:
                    r = m -1
            else:
                # nums[m] == nums[l]
                l += 1

        return False