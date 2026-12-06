class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        counter = Counter(nums)
        threshold = len(nums) // 3

        res= []
        for n in set(nums):
            if counter[n] > threshold:
                res.append(n)

        return res