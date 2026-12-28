class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        removals = 0
        for i in range(len(intervals)-1):
            if intervals[i][1] <= intervals[i+1][0]:
                continue
            removals += 1
        return removals


        