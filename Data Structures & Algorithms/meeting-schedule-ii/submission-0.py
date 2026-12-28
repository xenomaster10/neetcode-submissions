"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = [i.start for i in intervals]
        end = [i.end for i in intervals]
        starts.sort()
        end.sort(reverse= True)
        sol = 0
        curr = 0
        for start in range(starts):
            curr += 1
            while end[j] < start:
                curr -= 1
            sol = max(curr, sol)
        return sol
                


        