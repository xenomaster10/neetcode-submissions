class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return max(nums)
        max_robbed, prev_max_robbed = max(nums[1], nums[0]), nums[0]
        for i in range(2, n):
            prev_max_robbed, max_robbed = max_robbed, max(prev_max_robbed + nums[i], max_robbed)
        return max_robbed

