import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        min_heap = [-s for s in stones]
        heapq.heapify(min_heap)
        while len(min_heap) > 1:
            x, y = min_heap.heappop(),  min_heap.heappop()
            if x == y:
                continue
            else:
                heap.heappush(max(x,y))

        
        