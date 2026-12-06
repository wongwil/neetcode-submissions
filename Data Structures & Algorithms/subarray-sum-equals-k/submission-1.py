class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int)

        prefix[0] = 1 # if prefix[i] == k, prefix[i] - k is 0, which is always possible.
        currSum = 0

        res = 0
        for n in nums:
            currSum += n

            res += prefix[currSum - k]
            prefix[currSum] += 1

        return res