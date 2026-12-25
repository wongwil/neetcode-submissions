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
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        trie = Trie(wordDict)
        res = []

        def dfs(i, subres):
            if i == len(s):
                res.append(" ".join(subres.copy()))

            curr = trie.root
            for j in range(i, len(s)):
                if s[j] not in curr.children:
                    break

                curr = curr.children[s[j]]

                if curr.isWord:
                    subres.append(s[i:j+1])
                    dfs(j+1, subres)
                    subres.pop()


        dfs(0, [])
        return res
