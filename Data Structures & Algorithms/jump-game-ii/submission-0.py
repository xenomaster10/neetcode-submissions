class Solution:
    def jump(self, nums: List[int]) -> int:
        max_jump = 0
        pos = 0
        jumps = 0
        while pos<len(nums)-1:
            for i in range(pos,max_jump + 1):
                if pos + nums[i] >= max_jump:
                    max_jump = pos + nums[i]
                    pos = max_jump
            jumps += 1
        return jumps


