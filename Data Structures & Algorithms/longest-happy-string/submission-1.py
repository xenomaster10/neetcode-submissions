import heapq
class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        max_heap = [(-count, char) for count, char in [(a, "a"), (b, "b"), (c, "c")] if count > 0]
        heapq.heapify(max_heap)
        sol = []
        on_hold = None
        while max_heap:
            v, k = heapq.heappop(max_heap)
            v += 1
            print(k)
            sol.append(k)
            if on_hold:
                heapq.heappush(max_heap, on_hold)
                on_hold = None
            if v != 0:
                if len(sol) >= 2 and sol[-2:] == [k]*2:
                    on_hold = (v, k)
                else:
                    heapq.heappush(max_heap, (v,k))
                    on_hold = None
        return "" if on_hold and max_heap else "".join(sol) 
            

    