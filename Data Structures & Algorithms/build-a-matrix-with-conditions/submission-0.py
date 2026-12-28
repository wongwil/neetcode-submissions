class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        def kahn(edges):
            indegree = [0] * (k+1)
            adj = [[] for _ in range(k+1)]
            for u,v in edges:
                adj[u].append(v)
                indegree[v] += 1

            sortOrder = []

            q = deque(i for i in range(1, k+1) if indegree[i] == 0)

            while q:
                node = q.popleft()
                sortOrder.append(node)

                for neigh in adj[node]:
                    indegree[neigh] -= 1

                    if indegree[neigh] == 0:
                        q.append(neigh)

            return sortOrder

        rowOrder = kahn(rowConditions)
        if len(rowOrder) != k: return []

        colOrder = kahn(colConditions)
        if len(colOrder) != k: return []

        colIndex = {}
        for i in range(k):
            colIndex[colOrder[i]] = i

        res = [[0] * k for _ in range(k)]

        for i in range(k):
            res[i][colIndex[rowOrder[i]]] = rowOrder[i]

        return res

