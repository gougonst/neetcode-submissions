class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)

        leftBoundaries = [-1] * n
        rightBoundaries = [n] * n

        s = []
        for i in range(n):
            while s and heights[i] <= heights[s[-1]]:
                s.pop()
            if s:
                leftBoundaries[i] = s[-1]
            s.append(i)
        
        s = []
        for i in range(n - 1, -1, -1):
            while s and heights[i] <= heights[s[-1]]:
                s.pop()
            if s:
                rightBoundaries[i] = s[-1]
            s.append(i)

        maxArea = 0
        for i in range(n):
            maxArea = max(
                maxArea, 
                (rightBoundaries[i] - leftBoundaries[i] - 1) * heights[i]
            )
        return maxArea