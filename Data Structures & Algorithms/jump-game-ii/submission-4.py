class Solution:
    def jump(self, nums: List[int]) -> int:
        max_jump = 0
        pos = 0
        jumps = 0
        while max_jump  < len(nums)-1:
            for i in range(pos,max_jump + 1):
                if i + nums[i] > max_jump:
                    max_jump = i + nums[i]
                    pos = i
            jumps += 1
        return jumps


