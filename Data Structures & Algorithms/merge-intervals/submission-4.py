class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        n = len(intervals)
        intervals.sort()
        res = []

        i = 0
        while i < n:
            newInterval = intervals[i]
            while i < n and newInterval[1] >= intervals[i][0]:
                newInterval[1] = max(newInterval[1], intervals[i][1])
                i += 1
            res.append(newInterval)
        return res