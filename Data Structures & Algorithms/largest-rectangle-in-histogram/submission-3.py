class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        s = [] # (height, index)

        maxArea = 0
        for i, h in enumerate(heights):
            start = i
            while s and s[-1][0] > h:
                height, idx = s.pop()
                maxArea = max(maxArea, (i - idx) * height)
                start = idx
            s.append((h, start))

        for h, i in s:
            maxArea = max(maxArea, (n - i) * h)
        
        return maxArea