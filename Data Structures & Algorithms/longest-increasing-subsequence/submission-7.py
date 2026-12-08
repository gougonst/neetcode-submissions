class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n

        for i in range(n - 1, -1, -1):
            maxLen = 1
            for j in range(i + 1, n):
                if nums[i] < nums[j]:
                    maxLen = max(maxLen, 1 + dp[j])
            dp[i] = maxLen

        return max(dp)