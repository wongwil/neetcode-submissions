class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        events = []
        for passengers, von, bis in trips:
            events.append((von, passengers))
            events.append((bis, -passengers))

        events.sort()

        occupied = 0

        for event in events:
            occupied += event[1]

            if occupied > capacity:
                return False
        
        return True
            