class UnionFind:
    def __init__(self, size):
        self.size = size
        self.rank = [1] * size
        self.root = [i for i in range(size)]

    def find(self, node):
        curr = node

        while self.root[curr] != curr:
            curr = self.root[curr]

        return curr

    def union(self, u, v):
        rootU = self.find(u)
        rootV = self.find(v)
        if rootU == rootV:
            return False # not disjoint

        if self.rank[rootU] > self.rank[rootV]:
            self.root[rootV] = rootU
            self.rank[rootU] += self.rank[rootV]
        else:
            self.root[rootU] = rootV
            self.rank[rootV] += self.rank[rootU]
        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        unionFind = UnionFind(len(accounts))
        mailToAcc = {}
        for i, arr in enumerate(accounts): # i is accountId
            for email in arr[1:]:
                if email in mailToAcc:
                    unionFind.union(mailToAcc[email], i)
                else:
                    mailToAcc[email] = i

        accToEmails = defaultdict(list)

        for email, accId in mailToAcc.items():
            parentAccId = unionFind.find(accId)
            accToEmails[parentAccId].append(email)

        res = []
        for accId, emails in accToEmails.items():
            subres = [accounts[accId][0]]
            subres.extend(sorted(emails))
            res.append(subres)

        return res

        