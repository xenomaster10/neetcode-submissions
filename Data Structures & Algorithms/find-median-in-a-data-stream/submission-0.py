import heapq
class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        self.l_min, self.l_max = 0, 0

    def addNum(self, num: int) -> None:
        if self.l_max == self.l_min == 0:
            heapq.heappush(self.min_heap, num)
            self.l_min += 1
            return
        diff = self.l_min - self.l_max
        if diff == 0:
            if num >= self.min_heap[0]:
                heapq.heappush(self.min_heap, num)
                self.l_min += 1
            else:
                heapq.heappush(self.max_heap, -num)
                self.l_max += 1
        elif diff == 1:
            if num <= - self.min_heap[0]:
                heapq.heappush(self.max_heap, -num)
            else:
                right = heapq.heappop(self.min_heap)
                heapq.heappush(self.min_heap, num)
                heapq.heappush(self.max_heap, - right)
            self.l_max += 1
        elif diff == -1:
            if num >=  self.min_heap[0]:
                heapq.heappush(self.min_heap, num)
            else:
                left = - heapq.heappop(self.max_heap)
                heapq.heappush(self.max_heap, - num)
                heapq.heappush(self.min_heap, left)
            self.l_min += 1


    def findMedian(self) -> float:
        if ((self.l_min + self.l_max) % 2 == 0):
            return (self.min_heap[0] - self.max_heap[0]) / 2
        else:
            return self.min_heap[0] if self.l_min > self.l_max else - self.max_heap[0]
        