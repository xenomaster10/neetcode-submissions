class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        overlaps = [0]*len(intervals)
        intervals.sort()
        for i in range(len(intervals) - 1):
            for j in range(i + 1, len(intervals)):
                if intervals[i][1] > intervals[j][0]:
                    overlaps[i] += 1
                    overlaps[j] += 1
        overlaps.sort(reverse=True)
        i = 0
        surrSum = 0
        while surrSum < sum(overlaps) / 2:
            surrSum += overlaps[i]
            i += 1
        return overlaps

        