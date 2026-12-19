class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for asteroid in asteroids:
            currAsteroid = asteroid
            while stack and (currAsteroid < 0 and stack[-1] > 0):
                # collision
                if abs(currAsteroid) > abs(stack[-1]): 
                    # current one is larger
                    stack.pop()
                elif abs(currAsteroid) == abs(stack[-1]):
                    # both are the same weight
                    stack.pop()
                    currAsteroid = 0
                else:
                    # current one is smaller
                    currAsteroid = 0
                    break

            if abs(currAsteroid):
                stack.append(currAsteroid)

        return stack


            
