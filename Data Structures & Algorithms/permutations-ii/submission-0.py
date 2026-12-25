class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # only choose j at position i if not done already
        # => sort possible values and only put them at i if not done
        nums.sort()

        res = []
        # which element are we taking at position i?
        # can be anything except the ones already taken from all numbers
        def dfs(i, subres):
            if i == len(nums):
                res.append(subres.copy())
                return

            used = set()
            for j in range(i, len(nums)):
                if subres[j] in used:
                    continue

                used.add(subres[j])
                subres[i], subres[j] = subres[j], subres[i] 

                dfs(i+1, subres)

                subres[i], subres[j] = subres[j], subres[i]

        dfs(0, nums.copy())

        return res