class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        red = 0
        blue = len(nums) - 1

        i = 0
        while i <= blue:
            color = nums[i]

            if color == 0:
                nums[red], nums[i] = nums[i], nums[red]
                red += 1
            elif color == 2:
                nums[blue], nums[i] = nums[i], nums[blue]
                blue -= 1
                i -= 1

            i += 1

            