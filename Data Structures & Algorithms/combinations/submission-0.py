class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        # take i
        # skip i
        # backtracking

        res = []
        def dfs(i, subres):
            if len(subres) == k:
                res.append(subres.copy())
                return

            if i > n:
                return

            
            # skip
            dfs(i+1, subres)

            # take
            subres.append(i)
            dfs(i+1, subres)
            subres.pop()

            return

        dfs(1, [])
        return res


