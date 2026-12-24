class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1

        trappedWater = 0
        leftMax = height[l]
        rightMax = height[r]
        while l <= r:
            if leftMax < rightMax:
                leftMax = max(leftMax, height[l])
                trappedWater += leftMax - height[l]
                l += 1
            else:
                rightMax = max(rightMax, height[r])
                trappedWater += rightMax - height[r]
                r -= 1

        return trappedWater