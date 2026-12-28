import heapq
class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        heap = [[start, end, passangers] for passangers, start, end in trips]
        heapq.heapify(heap)
        passengers = []
        tot_passangers = 0
        location = 0
        while heap:
            if passengers and passengers[0][0] <= heap[0][0]:
                t, p = heapq.heappop(passengers)
                tot_passangers -= p
                continue
            f, t, p =heapq.heappop(heap)
            if tot_passangers + p > capacity:
                return False
            heapq.heappush(passengers, [t, p])
            tot_passangers += p
            location = f
            
        return True