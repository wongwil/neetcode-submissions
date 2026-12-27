class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        # a / c = a/b * b/c

        # find path where -> is the value. reversed is 1/value.

        graph = defaultdict(list)

        for edge, weight in zip(equations, values):
            a = edge[0]
            b = edge[1]

            graph[a].append((b, weight))
            graph[b].append((a, 1/weight))

        
        def getVal(von, target):
            visiting = set()

            def dfs(node):
                if node not in graph:
                    return -1
                    
                if node in visiting:
                    return 0

                if node == target:
                    return 1
                
                visiting.add(node)

                res = 1
                for child, w in graph[node]:
                    subres = dfs(child)

                    if subres > 0:
                        visiting.remove(node)
                        return res * subres * w

                visiting.remove(node)

                return -1 # no node found
            
            return dfs(von)

        res = []

        for query in queries:
            res.append(getVal(query[0], query[1]))

        return res