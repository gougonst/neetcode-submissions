"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        points = defaultdict(int)
        for interval in intervals:
            points[interval.start] += 1
            points[interval.end] -= 1

        overlapped = 0
        count = 0
        for point in sorted(points.keys()):
            overlapped += points[point]
            count = max(count, overlapped)
        return count