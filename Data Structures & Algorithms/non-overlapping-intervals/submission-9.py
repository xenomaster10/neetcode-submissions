class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        removals = 0
        curr = intervals[0]
        for i in range(1,len(intervals)-1):
            if curr[1] <= intervals[i][0]:
                curr = intervals[i]
                continue
            removals += 1
        return removals


        