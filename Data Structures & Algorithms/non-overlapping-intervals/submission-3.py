class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        n = len(intervals)
        intervals.sort(key=lambda x: (x[0], -x[1]))

        count = 0
        l, r = intervals[0]
        for i in range(1, n):
            if intervals[i][0] >= r:
                l, r = intervals[i]
            else:
                count += 1
                if intervals[i][1] <= r:
                    l, r = intervals[i]
        return count
        