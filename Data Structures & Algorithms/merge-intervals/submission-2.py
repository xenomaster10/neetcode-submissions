class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        curr = intervals[0]
        sol = []
        for i in range(1, len(intervals)):
            if curr[1] >= intervals[i][0]:
                curr = [curr[0], max(intervals[i][1], curr[1])]
            else:
                sol.append(curr)
                curr = intervals[i]
        sol.append(curr)
        return sol