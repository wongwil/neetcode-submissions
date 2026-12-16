class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        l = 0
        r = mountainArr.length() - 1

        peak = -1
        while l <= r:
            m = (r - l) // 2 + l

            middle = mountainArr.get(m)
            left = mountainArr.get(m-1)
            right = mountainArr.get(m+1)

            if left < middle > right:
                peak = m
                break
            elif left < middle < right:
                l = m + 1
            else:
                r = m - 1

        # search left part
        l = 0
        r = peak

        while l <= r:
            m = (r-l) // 2 + l

            middle = mountainArr.get(m)

            if middle == target:
                return m
            elif middle < target:
                l = m + 1
            else:
                r = m - 1

        # search right part
        l = peak
        r = mountainArr.length() - 1

        while l <= r:
            m = (r-l) // 2 + l

            middle = mountainArr.get(m)

            if middle == target:
                return m
            elif middle > target:
                l = m + 1
            else:
                r = m - 1

        return -1