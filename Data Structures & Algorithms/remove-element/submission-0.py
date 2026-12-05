class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)

        replaceIdx = n - 1
        counts = 0
        for i in range(n):                
            if nums[i] == val:
                while 0 <= replaceIdx and nums[replaceIdx] == val:
                    replaceIdx -= 1

                nums[i] = nums[replaceIdx]
                replaceIdx -= 1
                counts += 1

        return n - counts