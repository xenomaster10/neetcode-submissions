class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        stack = set([])
        for num in nums:
            if num in stack:
                return num
            else:
                stack.add(num)
