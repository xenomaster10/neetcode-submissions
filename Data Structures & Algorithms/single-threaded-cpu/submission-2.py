import heapq
class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        time = 0 
        min_heap = [task + [index] for index, task in enumerate(tasks)]
        heapq.heapify(min_heap)
        execution_pool = []
        res = []
        while min_heap or execution_pool:
            if min_heap and min_heap[0][0] <= time:
                start, duration, index = heapq.heappop(min_heap)
                heapq.heappush(execution_pool, [duration, index])
                continue
            if execution_pool:
                duration, index = heapq.heappop(execution_pool)
                time += duration
                res.append(index)
                continue
            start, duration, index = heapq.heappop(min_heap)
            res.append(index)
            time = start + duration

        return res 
            
