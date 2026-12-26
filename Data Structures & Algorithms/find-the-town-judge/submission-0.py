class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # indegree = n, outdegree = 0

        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for t in trust:
            indegree[t[1]] += 1
            outdegree[t[0]] += 1

        for i in range(1, n+1):
            if indegree[i] == n - 1 and outdegree[i] == 0:
                return i

        return -1