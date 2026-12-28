class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = nums[0], nums[nums[0]]
        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
        slow_sol = 0
        while slow_sol != slow:
            slow = nums[slow]
            slow_sol = nums[slow_sol]
        return slow
