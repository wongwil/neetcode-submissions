class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        # greedily select the most common letter
        res = ""

        # use a heap
        letters = [(-a, "a"), (-b, "b"), (-c, "c")]
        myheap = []

        for cnt, letter in letters:
            if cnt < 0:
                myheap.append((cnt, letter))

        heapq.heapify(myheap)

        prev = None
        while myheap:
            cnt, char = heapq.heappop(myheap)

            if len(res) > 1 and res[-1] == res[-2] == char:
                # get next
                if not myheap:
                    return res

                altCnt, altChar = heapq.heappop(myheap)
                res += altChar
                altCnt += 1

                if altCnt < 0:
                    heapq.heappush(myheap, (altCnt, altChar))
            else:
                res += char
                cnt += 1

            if cnt < 0:
                heapq.heappush(myheap, (cnt, char))

        return res


