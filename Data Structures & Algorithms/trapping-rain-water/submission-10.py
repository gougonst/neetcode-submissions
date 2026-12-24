class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) <= 2:
            return 0

        n = len(height)

        maxWallFromLeft = [height[0]]
        maxWallFromRight = [height[-1]]

        for i in range(1, n):
            maxWallFromLeft.append(max(height[i], maxWallFromLeft[i - 1]))
            maxWallFromRight.append(max(height[n - 1 - i], maxWallFromRight[i - 1]))

        trappedWater = 0
        for i in range(n):
            trappedWater += min(maxWallFromLeft[i], maxWallFromRight[n - 1 - i]) - height[i]

        return trappedWater