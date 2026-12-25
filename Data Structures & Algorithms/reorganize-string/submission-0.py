class Solution:
    def reorganizeString(self, s: str) -> str:
        # greedily select the most occuring character
        counter = Counter(s)

        myheap = [(-cnt, key) for key, cnt in counter.items()]
        heapq.heapify(myheap)

        res = ""
        prev = None
        while myheap or prev:
            if prev and not myheap: # no further characters to divide the previously used character
                return ""

            cnt, key = heapq.heappop(myheap)
            res += key
            
            if prev:
                heapq.heappush(myheap, prev)
                prev = None

            cnt += 1
            if cnt < 0:
                prev = (cnt, key)


        return res