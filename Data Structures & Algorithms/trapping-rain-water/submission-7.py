class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        stack = []

        total = 0
        for r in range(n):
            while stack and height[r] >= height[stack[-1]]:
                bottomHeight = height[stack.pop()]
                if stack:
                    l = stack[-1]
                    w = r - l - 1
                    total += (min(height[l], height[r]) - bottomHeight) * w
            stack.append(r)
        return total