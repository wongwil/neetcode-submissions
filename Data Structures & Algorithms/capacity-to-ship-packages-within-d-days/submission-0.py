class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def getDays(capacity):
            ship = 0
            time = 1
            for weight in weights:
                if weight + ship > capacity:
                    time += 1
                    ship = weight
                else:
                    ship += weight

            return time


        l = max(weights)
        r = sum(weights)

        while l < r:
            m = (r-l) // 2 + l

            if getDays(m) <= days:
                r = m
            else:
                l = m + 1

        return l