class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_k = []
        sol = []
        for i in range(len(nums)):
            heapq.heappush(max_k, [-nums[i],i])
            while max_k[0][1] <= i - k:
                heapq.heappop(max_k)
            if i >= k - 1:
                sol.append(-max_k[0][0])
        return sol
                