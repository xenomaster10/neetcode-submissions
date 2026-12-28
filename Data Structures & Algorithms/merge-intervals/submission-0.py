class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        curr = intervals[0]
        sol = []
        for i in range(1, len(intervals)-1):
            if curr[1] >= intervals[i][0]:
                curr = (curr[0], max(intervals[i][1], curr[1]))
            else:
                sol.append(curr)
                curr = intervals[i]
        return sol
