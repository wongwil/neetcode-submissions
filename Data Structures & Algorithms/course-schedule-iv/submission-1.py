class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        # dfs with (node, target)
        graph = defaultdict(list)

        for pre in prerequisites:
            graph[pre[1]].append(pre[0])

        dp = {}
        visited = set()
        def dfs(node, target):
            if node in visited:
                return False

            if node == target:
                dp[(node, target)] = True
                return True
            
            if (node, target) in dp:
                return dp[(node, target)]

            visited.add(node)

            for neigh in graph[node]:
                if dfs(neigh, target):
                    dp[(node, target)] = True
                    visited.remove(node)
                    return dp[(node, target)]

            visited.remove(node)

            dp[(node, target)] = False
            return dp[(node, target)]


        res = []
        for q in queries:
            res.append(dfs(q[1], q[0]))

        return res