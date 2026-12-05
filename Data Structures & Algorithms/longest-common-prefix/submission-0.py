class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        minlength = float("Inf")

        for s in strs:
            minlength = min(minlength, len(s))

        res = ""
        for i in range(minlength):
            c = s[i]
            for s in strs:
                if s[i] != c:
                    return res

            res += c

        return res