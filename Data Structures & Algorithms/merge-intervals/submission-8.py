class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sol = []
        intervals.sort()
        curr = intervals[0]
        for i in range(1, len(intervals)):
            if curr[1] < intervals[i][0]:
                sol.append(curr)
                curr = intervals[i]
                continue
            curr = [curr[0], max(intervals[i][1],curr[1])]
        sol.append(curr)
        return sol
            

        