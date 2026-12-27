class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]

        graph = defaultdict(list)
        degree = [0] * n

        for edge in edges:
            u, v = edge[0], edge[1]
            graph[u].append(v)
            graph[v].append(u)
            degree[u] += 1
            degree[v] += 1

        q = deque([i for i in range(n) if degree[i] == 1])

        remainingNodes = n
        while remainingNodes > 2:
            qlen = len(q)
            remainingNodes -= qlen
            for i in range(qlen):
                node = q.popleft()
                for child in graph[node]:
                    degree[child] -= 1

                    if degree[child] == 1:
                        q.append(child)

        return list(q)