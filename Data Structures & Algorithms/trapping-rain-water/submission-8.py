class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        l, r = 0, n - 1
        leftMax = height[l]
        rightMax = height[r]

        total = 0
        while l < r:
            if leftMax > rightMax:
                total += rightMax - height[r]
                r -= 1
                rightMax = max(rightMax, height[r])
            else:
                total += leftMax - height[l]
                l += 1
                leftMax = max(leftMax, height[l])
        return total