class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # sliding window
        myset = set()

        l = 0
        r = 0

        for r in range(len(nums)):
            if nums[r] in myset:
                return True
            
            myset.add(nums[r])

            if (r - l + 1) > k:
                myset.remove(nums[l])
                l += 1

        return False