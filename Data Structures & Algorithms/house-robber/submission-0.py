class Solution:
    def rob(self, nums: List[int]) -> int:
        best = [0] * len(nums)                  # fix 1: create slots up front
        #define the base case
        if len(nums) == 1:
            return nums[0]
        best[0] = nums[0]
        best[1] = max(nums[0], nums[1])
        for i in range(2, len(nums)):           # fix 2 + 3: loop variable is i, goes up to the last index
            best[i] = max(nums[i] + best[i-2], best[i-1])
        return best[-1]                         # fix 4: return the last entry