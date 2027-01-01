class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        res = [0] * n # which room is used how many times
        meetings.sort()
        used = [] # used rooms (endDate, roomId)
        free = [i for i in range(n)] # free rooms (roomId)
        heapq.heapify(free)

        for start, end in meetings:
            # 1) push all used rooms to free rooms
            while used and used[0][0] <= start:
                _, roomId = heapq.heappop(used)
                heapq.heappush(free, roomId)

            # 2) if no available rooms, find one
            newEndDate = None
            if not free:
                endDate, roomId = heapq.heappop(used)
                newEndDate = (end-start) + endDate
                heapq.heappush(free, roomId)

            # 3) take available room
            roomId = heapq.heappop(free)
            res[roomId] += 1
            if newEndDate:
                # push delayed meeting
                heapq.heappush(used, (newEndDate, roomId))
            else:
                # push normal meeting
                heapq.heappush(used, (end, roomId))

        # find maximum number of used
        maximum = 0
        for subres in res:
            maximum = max(subres, maximum)

        for room in range(n):
            if res[room] == maximum:
                return room

        return -1