class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        tails = [nums[0]]

        for i in range(1, n):
            idx = self.lowerBound(tails, nums[i])
            if idx == len(tails):
                tails.append(nums[i])
            else:
                tails[idx] = nums[i]
        
        return len(tails)


    def lowerBound(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        res = len(nums)
        while l <= r:
            m = l + (r - l) // 2
            if nums[m] >= target:
                res = m
                r = m - 1
            else:
                l = m + 1
        return res