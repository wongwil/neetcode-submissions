class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x

        best = 0
        while l < r:
            m = (r - l) // 2 + l + 1
            res = m*m

            if res <= x:
                l = m
            else:
                r = m - 1

        return l