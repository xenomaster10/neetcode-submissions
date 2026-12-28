import heapq
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        count = 0
        res = w
        capital_heap = [[c,i] for i,c in enumerate(capital) if c > w]
        profit_heap = [-p for i,p in enumerate(profits) if capital[i] <= w]
        heapq.heapify(profit_heap)
        heapq.heapify(capital_heap)
        while profit_heap and count < k:
            p = - heapq.heappop(profit_heap)
            res += p
            count += 1
            while capital_heap and capital_heap[0][0] <= res:
                c, i = heapq.heappop(capital_heap)
                heapq.heappush(profit_heap, - profits[i])
        return res
            
            
