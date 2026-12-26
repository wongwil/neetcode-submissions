class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        alienorder = {}

        i = 0
        for c in order:
            alienorder[c] = i
            i += 1

        # compare two adjacent words
        for j in range(len(words) - 1):
            curr = words[j]
            nextword = words[j+1]

            for a in range(len(curr)):
                if a == len(nextword):
                    return False

                if curr[a] == nextword[a]:
                    continue

                if alienorder[curr[a]] < alienorder[nextword[a]]:
                    break
                else:
                    return False

        return True