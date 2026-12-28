class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        # dijkstra

        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        ROWS = len(heights)
        COLS = len(heights[0])
        distance = {}
        for i in range(ROWS):
            for j in range(COLS):
                distance[(i, j)] = float("Inf")
        
        distance[(0,0)] = 0

        myheap = [(0, (0,0))] # i,j, distance
        visited = set()

        def getAbsDistance(ai, aj, bi, bj):
            return abs(heights[ai][aj] - heights[bi][bj])

        while myheap:
            dist, node = heapq.heappop(myheap)

            if node in visited:
                continue

            visited.add(node)
            for d in directions:
                nexti, nextj = node[0] + d[0], node[1] + d[1]

                if nexti < 0 or nextj < 0 or nexti >= ROWS or nextj >= COLS:
                    continue

                if (nexti, nextj) in visited:
                    continue

                newdistance = max(distance[(node[0], node[1])], getAbsDistance(node[0], node[1], nexti, nextj))
                if newdistance < distance[(nexti, nextj)]:
                    distance[(nexti, nextj)] = newdistance
                    heapq.heappush(myheap, (newdistance, (nexti, nextj)))

        return distance[(ROWS-1, COLS-1)]