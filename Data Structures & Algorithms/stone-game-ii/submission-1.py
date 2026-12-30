class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        dp = {}
        def dfs(alice, i, M):
            if i == len(piles):
                return 0

            if (alice, i, M) in dp:
                return dp[(alice, i, M)]

            points = 0 
            res = 0 if alice else float("Inf")
            for X in range(1, 2 * M + 1):
                if i + X > len(piles):
                    break

                points += piles[i+X-1]
                
                if alice:
                    res = max(res, points + dfs(not alice, i+X, max(M, X)))
                else:
                    res = min(res, dfs(not alice, i+X, max(M, X))) # do not add points of bob. 
                    # only try to minimize alices points

            dp[(alice, i, M)] = res
            return dp[(alice, i, M)]

        return dfs(True, 0, 1)