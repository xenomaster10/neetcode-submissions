class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        min_cost, prev_min_cost =  0, 0
        for i in range(2, len(cost) + 1):
            prev_min_cost, min_cost = min_cost, min(prev_min_cost + cost[i - 2], min_cost + cost[i - 1])
        return min_cost

