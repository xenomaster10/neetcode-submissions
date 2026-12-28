class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        sol = []
        if len(intervals) == 0:
            return [newInterval]
        for i in range(len(intervals)):
            if intervals[i][1] < newInterval[0]:
                sol.append(intervals[i])
                continue
            if intervals[i][0] > newInterval[1]:
                sol += [newInterval] + intervals[i:]
                break
            newInterval = [min(intervals[i][0],newInterval[0]),max(intervals[i][1],newInterval[1])]
            if i == len(intervals) -1: sol.append(newInterval)
        return sol
