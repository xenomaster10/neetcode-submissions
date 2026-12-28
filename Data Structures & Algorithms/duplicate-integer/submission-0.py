class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        memo = {}
        for num in nums:
            if num in memo:
                return True
            else:
                memo.add(num)
        return False