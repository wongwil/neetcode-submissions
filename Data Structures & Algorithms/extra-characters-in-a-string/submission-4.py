class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

class Trie:
    def __init__(self, words):
        self.root = TrieNode()
        for word in words:
            curr = self.root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            
            curr.isWord = True

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        root = Trie(dictionary).root
        dp = {}
        def dfs(i):
            if i in dp:
                return dp[i]

            # option 1: skip i
            if i == len(s):
                return 0

            res = 1 + dfs(i+1)

            # option 2: test all substrings
            node = root
            for j in range(i, len(s)):
                if s[j] not in node.children:
                    break
                node = node.children[s[j]]
                if node.isWord:
                    res = min(res, dfs(j+1))
            
            dp[i] = res

            return dp[i]

        return dfs(0)