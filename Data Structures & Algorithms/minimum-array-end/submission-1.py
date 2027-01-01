class Solution:
    def minEnd(self, n: int, x: int) -> int:
        res = x
        n = n-1
        bit = 0 # current position at x

        while n > 0:
            if x & (1 << bit) == 0: # a free 0
                # consume n
                if n & 1:
                    res = res | (1 << bit) # set current position to 1 if n is 1

                n = n >> 1 # consumed LSB of n

            bit += 1

        return res
