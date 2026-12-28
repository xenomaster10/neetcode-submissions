"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = [i.start for i in intervals]
        end = [i.end for i in intervals]
        starts.sort()
        heapq.heapify(end)
        sol = 0
        curr = 0
        for start in starts:
            curr += 1
            while heapq.heappop(end) <= start:
                j += 1
                curr -= 1
            sol = max(curr, sol)
        return sol
                


        