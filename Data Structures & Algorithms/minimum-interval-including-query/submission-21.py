import heapq
class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        sortedQueries = [[query, i] for i, query in enumerate(queries)]
        sortedQueries.sort()
        minHeap = []
        sol = [-1]*len(queries)
        j = 0
        for query, i in sortedQueries:
            while j < len(intervals) and intervals[j][0] <= query:
                heapq.heappush(minHeap,(intervals[j][1] - intervals[j][0] + 1, intervals[j][1]))
                j += 1

            while minHeap and minHeap[0][1] < query:
                heapq.heappop(minHeap)
            
            if min_heap:
                sol[index] = min_heap[0][0]

        return sol
                
                        