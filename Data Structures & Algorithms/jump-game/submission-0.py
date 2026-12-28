class Solution:
    def canJump(self, nums: List[int]) -> bool:
        max_jump = 0
        for i, num in enumerate(nums[:-1]):
            max_jump = max(max_jump, i + num)
            if max_jump <= i:
                return False
        return True
