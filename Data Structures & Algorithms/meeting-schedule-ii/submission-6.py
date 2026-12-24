"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        timepoints = defaultdict(int)
        for interval in intervals:
            timepoints[interval.start] += 1
            timepoints[interval.end] -= 1

        maxRoom = 0
        curRoom = 0
        for timepoint in sorted(timepoints.keys()):
            curRoom += timepoints[timepoint]
            maxRoom = max(maxRoom, curRoom)

        return maxRoom