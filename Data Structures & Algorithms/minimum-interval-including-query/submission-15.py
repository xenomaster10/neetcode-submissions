import heapq
class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        sortedQueries = [[query, i] for i, query in enumerate(queries)]
        heapq.heapify(sortedQueries)
        sol = [math.inf]*len(queries)
        j = lastMin = 0    
        while sortedQueries:
            query, index = heapq.heappop(sortedQueries)
            while j < len(intervals):
                if query >= intervals[j][0] and query <= intervals[j][1]:
                    sol[index] = min(sol[index], intervals[j][1] - intervals[j][0] + 1)
                    lastMin = j
                elif query > intervals[j][1]:
                    j = lastMin
                    break
                j += 1

        return sol
                
                        