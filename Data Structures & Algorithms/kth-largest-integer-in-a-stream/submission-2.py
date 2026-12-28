import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = heapq.heapify(nums)

        while len(self.heap) >  k:
            self.heap.pop()
        

    def add(self, val: int) -> int:
        heap.add(val)
        self.heap.pop()

        return heap[0]
