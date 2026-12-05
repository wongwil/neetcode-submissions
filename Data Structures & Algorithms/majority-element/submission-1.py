class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majorityelement = -1
        majoritycnt = 0

        for n in nums:
            if n == majorityelement:
                majoritycnt += 1
            elif majoritycnt == 0:
                majorityelement = n
                majoritycnt = 1
            else:
                majoritycnt -= 1

        return majorityelement