import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        min_heap = [-s for s in stones]
        heapq.heapify(min_heap)
        while len(min_heap) > 1:
            x, y = heapq.heappop(min_heap),  heapq.heappop(min_heap)
            if x == y:
                continue
            else:
                heapq.heappush(min_heap, x-y)
        return -min_heap[0] if min_heap else 0
        
        