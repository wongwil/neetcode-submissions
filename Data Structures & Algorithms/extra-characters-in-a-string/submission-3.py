class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isWord = False

class Trie:
    def __init__(self, words):
        self.root = TrieNode()

        for word in words:
            curr = self.root
            for c in word:
                index = ord(c) - ord('a')

                if not curr.children[index]:
                    curr.children[index] = TrieNode()

                curr = curr.children[index]
            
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
                index = ord(s[j]) - ord('a')
                if not node.children[index]:
                    break
                node = node.children[index]
                if node.isWord:
                    res = min(res, dfs(j+1))
            
            dp[i] = res

            return dp[i]

        return dfs(0)