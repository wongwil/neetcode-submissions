class UnionFind:
    def __init__(self, n):
        self.n = n
        self.root = [i for i in range(n)]
        self.components = n
        self.rank = [1 for i in range(n)]

    def find(self, node):
        curr = node

        while curr != self.root[curr]:
            curr = self.root[curr]

        return curr

    def union(self, a, b):
        rootA = self.find(a)
        rootB = self.find(b)

        if rootA == rootB:
            return False

        if self.rank[rootB] > self.rank[rootA]:
            rootA, rootB = rootB, rootA

        self.root[rootB] = self.root[rootA]
        self.rank[rootA] += self.rank[rootB]
        self.components -= 1
        return True

class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        primeToNum = {}
        unionFind = UnionFind(len(nums))
        for i, num in enumerate(nums):
            f = 2

            while f * f <= num:
                if num % f == 0:
                    if f in primeToNum:
                        unionFind.union(primeToNum[f], i)
                    else:
                        primeToNum[f] = i
                    while num % f == 0:
                        num = num // f

                f += 1

            # check if num is still a prime factor
            if num > 1:
                if num in primeToNum:
                    unionFind.union(primeToNum[num], i)
                else:
                    primeToNum[num] = i

        return unionFind.components == 1
        