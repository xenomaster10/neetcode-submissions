class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i = 0
        sol = []
        if not intervals: return [newInterval]
        while i < len(intervals) and newInterval[0] > intervals[i][1]:
            sol.append(intervals[i])
            i+=1
        l = intervals[i][0] if intervals[i][0] < newInterval[0] else newInterval[0]
        i = len(intervals) - 1
        while newInterval[1] < intervals[i][0]:
            i-=1
        r = intervals[i][1] if intervals[i][1] > newInterval[1] else newInterval[1]
        sol.append([l,r])
        sol += intervals[i+1:]

        return sol