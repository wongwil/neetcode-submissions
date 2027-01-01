class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        radiants = deque()
        dires = deque()
        for i in range(len(senate)):
            if senate[i] == "R":
                radiants.append(i)
            else:
                dires.append(i)

        while radiants and dires:
            playerR = radiants.popleft()
            playerD = dires.popleft()

            if playerR < playerD:
                radiants.append(len(senate) + playerR)
            else:
                dires.append(len(senate) + playerD)

        if radiants:
            return "Radiant"
        else:
            return "Dire"