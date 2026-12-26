class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        # pick the one with the highest gain what is within w
        
        # for each k, push all projects that are smaller than w

        projects = deque([(capital, profit) for capital, profit in sorted(zip(capital, profits))])
        prioheap = []
        for i in range(k):
            while projects and projects[0][0] <= w:
                capital, profit = projects.popleft()
                heapq.heappush(prioheap, -(profit))

            if prioheap:
                profit = -heapq.heappop(prioheap)
                w += profit

        return w

