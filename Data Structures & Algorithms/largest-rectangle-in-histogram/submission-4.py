class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        
        leftBoundaries = [-1] * n
        s = []
        for i in range(n):
            start = i
            while s and heights[s[-1]] >= heights[i]:
                idx = s.pop()
                start = leftBoundaries[idx]
            leftBoundaries[i] = start
            s.append(i)

        rightBoundaries = [n] * n
        s = []
        for i in range(n - 1, -1, -1):
            start = i
            while s and heights[s[-1]] >= heights[i]:
                idx = s.pop()
                start = rightBoundaries[idx]
            rightBoundaries[i] = start
            s.append(i)

        maxArea = 0
        for i in range(n):
            maxArea = max(
                maxArea, 
                (rightBoundaries[i] - leftBoundaries[i] + 1) * heights[i]
            )
        
        return maxArea
