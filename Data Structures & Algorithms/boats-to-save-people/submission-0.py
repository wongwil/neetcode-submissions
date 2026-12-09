class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        # sort it, two pointer

        people.sort()

        l = 0
        r = len(people) - 1
        res = 0
        while l <= r:
            if people[l] + people[r] <= limit:
                res += 1
                r -= 1
                l += 1
            else:
                # too large. we choose greedily the larger amount of people
                res += 1
                r -= 1

        return res

        # 1,2,3,3,3. 
        #