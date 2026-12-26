class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        
        q = deque([("0000", 0)])
        visited = set(deadends)

        if "0000" in visited:
            return -1
            
        visited.add("0000")
        while q:
            lock, turns = q.popleft()

            if lock == target:
                return turns

            for child in self.getChildren(lock):
                if child in visited:
                    continue

                q.append((child, turns+1))
                visited.add(child)

        return -1

    def getChildren(self, lock):
        res = []

        for j in range(4):
            digit = str((int(lock[j]) + 1) % 10)
            res.append(lock[:j] + digit + lock[j+1:])

            digit = str((int(lock[j]) - 1 + 10) % 10)
            res.append(lock[:j] + digit + lock[j+1:])

        return res