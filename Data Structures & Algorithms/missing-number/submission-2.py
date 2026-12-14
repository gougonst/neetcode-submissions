class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        totalSum = n * (n + 1) / 2

        res = totalSum
        for num in nums:
            res -= num
        return int(res)