class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x

        best = 0
        while l <= r:
            m = (r - l) // 2 + l
            res = m*m

            if res == x:
                return m
            elif res > x:
                r = m - 1
            else:
                best = m
                l = m + 1

        return best