class UnionFind:
    def __init__(self, n):
        self.size = n
        self.root = [i for i in range(n)]
        self.rank = [1 for i in range(n)]
        self.components = n

    def find(self, node):
        curr = node

        while curr != self.root[curr]:
            curr  = self.root[curr]

        return curr

    def union(self, a, b):
        rootA = self.find(a)
        rootB = self.find(b)

        if rootA == rootB:
            return False

        if self.rank[rootA] < self.rank[rootB]:
            rootA, rootB = rootB, rootA

        self.root[rootB] = rootA
        self.rank[rootA] += self.rank[rootB]
        self.components -= 1 # combined two components into one
        return True


class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        edges = [(u,v,w,i) for i, (u,v,w) in enumerate(edges)] # preserve original index i

        edges.sort(key=lambda x: x[2]) # sort by weight
        def kruskal(skipj=-1, forcej=-1): # optional edges that will be skipped or forced
            totalWeight = 0 # weight of MST

            unionFind = UnionFind(n)

            if forcej > -1: # force an edge if needed
                u,v,w,_ = edges[forcej]
                unionFind.union(u,v)
                totalWeight += w

            for j, (u,v,w,_) in enumerate(edges):

                if j == skipj or j == forcej:
                    continue

                if unionFind.union(u,v):
                    totalWeight += w

            if unionFind.components > 1:
                return float("Inf")

            return totalWeight


        # actual problem
        # find W, the reference MST
        W = kruskal() # no skips or forces

        criticals = []
        pseudocriticals = []
        # test every edge
        for j, (u,v,w,i) in enumerate(edges):
            # experiment 1: create MST without current edge
            W_a = kruskal(skipj=j)

            if W_a > W:
                criticals.append(i)
                continue

            # W_a == W, but when forcing the edge, will we reach the same MST?
            W_b = kruskal(forcej=j)  # experiment 2: create MST with forcing current edge
            if W_b == W:
                pseudocriticals.append(i)
            
        return [criticals, pseudocriticals]
           


            

        