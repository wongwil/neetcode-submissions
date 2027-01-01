class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        # BFS
        q = deque([])
        q.append(0)
        target = len(s) - 1

        farthest = 0
        while q:
            node = q.popleft()
            start = max(node + minJump, farthest + 1)
            end = min(node + maxJump, len(s) - 1)

            for j in range(start, end+1):
                if s[j] == "0":
                    if j == target:
                        return True

                    q.append(j)

            farthest = max(end, farthest)

        
        return False