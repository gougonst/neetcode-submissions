class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0, 0] for _ in range(n)]

        dp[0] = [nums[0], nums[0]]

        maxVal = nums[0]
        for i in range(1, n):
            dp[i][0] = max(nums[i], nums[i] * dp[i - 1][0], nums[i] * dp[i - 1][1])
            dp[i][1] = min(nums[i], nums[i] * dp[i - 1][0], nums[i] * dp[i - 1][1])
            maxVal = max(maxVal, dp[i][0])

        return maxVal