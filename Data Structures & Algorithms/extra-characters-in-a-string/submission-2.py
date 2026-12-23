class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        myset = set(dictionary)

        dp = {}
        def dfs(i):
            if i in dp:
                return dp[i]

            # option 1: skip i
            if i == len(s):
                return 0

            res = 1 + dfs(i+1)

            # option 2: test all substrings
            for j in range(i, len(s)):
                if s[i:j+1] in myset:
                    res = min(res, dfs(j+1))
            
            dp[i] = res

            return dp[i]

        return dfs(0)