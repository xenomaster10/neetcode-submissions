class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i = 0
        sol = []
        while i < len(intervals) and newInterval[0] > intervals[i][1]:
            sol.append(intervals[i])
            i+=1
        l = min(intervals[i][0], newInterval[0])
        while i< len(intervals) and newInterval[1] >= intervals[i][0]:
            newInterval[0] = min(intervals[i][0], newInterval[0])
            newInterval[1] = max(intervals[i][1], newInterval[1])
            i += 1
        sol.append(newInterval)
        sol += intervals[i:]

        return sol