class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        if sum(nums) % k != 0:
            return False

        target = sum(nums) / k

        sides = [0] * k

        nums.sort(reverse=True)

        def dfs(i):
            if i == len(nums):
                return all([side == target for side in sides])

            for side in range(0, k):
                if sides[side] + nums[i] > target:
                    continue

                if side > 0 and sides[side] == sides[side-1]:
                    continue

                sides[side] += nums[i]

                if dfs(i+1):
                    return True

                sides[side] -= nums[i]

            return False

        return dfs(0)