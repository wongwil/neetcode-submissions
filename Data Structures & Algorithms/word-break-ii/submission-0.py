class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        myset = set(wordDict)

        res = []

        def dfs(i, subres):
            if i == len(s):
                res.append(" ".join(subres.copy()))

            for prefix in myset:
                if s[i:i+len(prefix)] == prefix:
                    subres.append(prefix)
                    dfs(i+len(prefix), subres)
                    subres.pop()

        dfs(0, [])
        return res
