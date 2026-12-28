class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        sol = []
        for i in range(len(intervals)):
            if intervals[i][1] < newInterval[0]:
                sol.append(intervals[i])
            elif newInterval[1] < intervals[i][0]:
                sol.append(newInterval)
                newInterval = intervals[i]
            else:
                l, r = min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])
                newInterval = [l,r]
        sol.append(newInterval)
        return sol