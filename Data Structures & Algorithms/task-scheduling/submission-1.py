import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        occ = {}
        for task in tasks:
            occ[task] = occ.get(task,0) - 1
        freqs = list(occ.values())
        heapq.heapify(freqs)
        deq = deque()
        time = 0
        while freqs or deq:
            time += 1

            if freqs:
                freq = heapq.heappop(freqs) + 1
                if freq < 0:
                    deq.append((freq, time + n))
            
            if deq and deq[0][1] == time:
                # Push the task back into the max heap
                heapq.heappush(freqs, deq.popleft()[0])
                
        return time