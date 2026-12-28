class Solution:
    def rob(self, nums: List[int]) -> int:
        if n <= 2:
            return max(nums)
        max_robbed, prev_max_robbed = nums[1], nums[0]
        for i in range(2, len(nums)):
            prev_max_robbed, max_robbed = max_robbed, max(prev_max_robbed + nums[i], max_robbed)
        return max_robbed

