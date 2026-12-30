class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)

        maxArea = 0
        s = [] # (idx, height)
        for i, h in enumerate(heights):
            start = i
            while s and s[-1][1] >= h:
                idx, height = s.pop()
                maxArea = max(
                    maxArea, 
                    (i - idx) * height
                )
                start = idx
            s.append((start, h))

        for i, h in s:
            maxArea = max(
                maxArea, 
                (n - i) * h
            )
            
        return maxArea