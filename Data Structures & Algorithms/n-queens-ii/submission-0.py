class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        negDiag = set()
        posDiag = set()

        res = 0
        def dfs(r):
            nonlocal res
            if r == n:
                res += 1
                return

        
            for c in range(n):
                if c in cols: 
                    continue

                if (r-c) in negDiag or (r+c) in posDiag:
                    continue

                
                cols.add(c)
                negDiag.add(r-c)
                posDiag.add(r+c)
                dfs(r+1)
                cols.remove(c)
                negDiag.remove(r-c)
                posDiag.remove(r+c)

        dfs(0)
        return res