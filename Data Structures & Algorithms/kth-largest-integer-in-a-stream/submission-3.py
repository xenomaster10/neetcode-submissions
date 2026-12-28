import heapq

class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = nums
        
        # 1. Turn the initial list into a heap
        heapq.heapify(self.heap)
        
        # 2. Trim the heap so it only contains the k largest elements
        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        # 3. Add the new value to the heap
        heapq.heappush(self.heap, val)
        
        # 4. If we exceeded k, remove the smallest (the non-top-k element)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
            
        # 5. The root of our min-heap is now the kth largest
        return self.heap[0]