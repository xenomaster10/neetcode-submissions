import heapq

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        min_heap = [ task + [i] for i, task in enumerate(tasks)]
        heapq.heapify(min_heap)
        time = 0
        available = []
        res = []
        while min_heap or available:
            while available:
                duration, index = heapq.heappop(available)
                res.append(index)
                time += duration
                while min_heap and min_heap[0][0] <= time:
                    start, duration, index = heapq.heappop(min_heap)
                    heapq.heappush(available,[duration, index])
            while min_heap and min_heap[0][0] <= time:
                start, duration, index = heapq.heappop(min_heap)
                heapq.heappush(available,[duration, index])
            if not available and min_heap:
                start, duration, index = heapq.heappop(min_heap)
                res.append(index)
                time = start + duration

        return res
        
            