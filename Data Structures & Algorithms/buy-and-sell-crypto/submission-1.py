class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cur_min = prices[0]
        max_revenue = 0
        for i in range(1,len(prices)):
            cur_min = min(cur_min, prices[i])
            max_revenue = max(max_revenue, prices[i]- cur_min)
        return max_revenue
