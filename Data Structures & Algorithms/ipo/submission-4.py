import heapq
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        capital_heap = [[c,i] for i,c in enumerate(capital)]
        heapq.heapify(capital_heap)
        profit_heap = []
        
        for _ in range(k):
            while capital_heap and capital_heap[0][0] <= w:
                c, i = heapq.heappop(capital_heap)
                heapq.heappush(profit_heap, -profits[i])
                
            if not profit_heap:
                break
                
            w += -heapq.heappop(profit_heap)
            
        return w 
            
            
