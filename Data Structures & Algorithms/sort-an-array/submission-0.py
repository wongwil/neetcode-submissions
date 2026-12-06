class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def mergesort(nums):
            if len(nums) < 2:
                return nums.copy()

            m = len(nums) // 2

            A = mergesort(nums[:m])
            B = mergesort(nums[m:])

            res = []

            i,j = 0,0

            while i < len(A) and j < len(B):
                if A[i] <= B[j]:
                    res.append(A[i])
                    i += 1
                else:
                    res.append(B[j])
                    j += 1

            # expand the rest since we finished reading one of them
            res.extend(A[i:])
            res.extend(B[j:])

            return res

        return mergesort(nums)

