class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        values = set([])
        for num in nums:
            if num in values:
                values.remove(num)
            else:
                values.add(num)
        return next(iter(values))
