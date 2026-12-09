class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        dp = nums[-1]
        maxVal = dp

        for i in range(n - 2, -1, -1):
            dp = max(nums[i], nums[i] + dp)
            maxVal = max(maxVal, dp)

        return maxVal