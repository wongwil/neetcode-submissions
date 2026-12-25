class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        # find 4 equal sums
        if sum(matchsticks) % 4 != 0:
            return False

        target = sum(matchsticks) // 4
        matchsticks.sort(reverse=True)
        # put it in 1st, 2nd, 3rd or 4th stack
        sides = [0] * 4
        def dfs(i):
            if i == len(matchsticks):
                return sides[0] == sides[1] == sides[2] == sides[3] == target

            for side in range(4):
                if sides[side] + matchsticks[i] > target:
                    continue

                if side > 0 and sides[side] == sides[side-1]:
                    continue

                sides[side] += matchsticks[i]

                if dfs(i+1):
                    return True

                sides[side] -= matchsticks[i]

            return False

        return dfs(0)