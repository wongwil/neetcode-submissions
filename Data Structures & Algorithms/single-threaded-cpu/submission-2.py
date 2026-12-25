class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        # priority: proTime, then index
        mytasks = [(val[0], val[1], index) for index, val in enumerate(tasks)]

        myheap = []
        myqueue = deque(sorted(mytasks))

        res = []
        time = 0
        while len(res) < len(mytasks):
            if not myheap and time < myqueue[0][0]:
                time = myqueue[0][0] # idle processor will jump to next task in queue

            while myqueue and time >= myqueue[0][0]: # put all tasks in the queue in the heap
                enqTime, proTime, index = myqueue.popleft()
                heapq.heappush(myheap, (proTime, index))

            if myheap: # process one task from the heap
                proTime, index = heapq.heappop(myheap)
                time += proTime
                res.append(index)

        return res