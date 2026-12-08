class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        replaceindex = 0

        for i in range(len(nums)):
            if i > 0 and nums[i-1] == nums[i]:
                continue
            else:
                nums[replaceindex] = nums[i]
                replaceindex += 1

        return replaceindex