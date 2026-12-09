class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        myheap = []

        for num in arr:
            heapq.heappush(myheap, (abs(num-x), num))


        res = []

        while myheap and len(res) < k:
            res.append(heapq.heappop(myheap)[1])

        return sorted(res)