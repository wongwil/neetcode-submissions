class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        flip = 0 # 0 if not set, -1 if right is smaller, 1 if right is larger

        currMax = 0
        res = 0
        for k in range(len(arr) - 1):
            if arr[k] < arr[k+1] and flip != 1:
                currMax += 1
                res = max(res, currMax)
                flip = 1
            elif arr[k] > arr[k+1] and flip != -1:
                currMax += 1
                res = max(res, currMax)
                flip = -1
            else:
                if arr[k] == arr[k+1]:
                    flip = 0
                    currMax = 0
                else:
                    # it's a alternating sequence again but at the wrong side
                    currMax = 1
                    flip = 1 if arr[k] < arr[k+1] else -1

                res = max(res, currMax)

        return res + 1