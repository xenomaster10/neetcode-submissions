import heapq
class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        sortedQueries = [[query, i] for i, query in enumerate(queries)]
        heapq.heapify(sortedQueries)
        sol = []
        j = 0    
        while sortedQueries:
            query, index = heapq.heappop(sortedQueries)
            print(index)
            while j < len(intervals):
                if query >= intervals[j][0] and query <= intervals[j][0]:
                    sol[index] = intervals[j][1] - intervals[j][0] + 1
                elif query < intervals[j][0]:
                    sol[index] = -1
                else:
                    j += 1
            if j == len(intervals) and query > intervals[-1]:
                sol[index] = -1

        return sol
                
                        