class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        values = set([])
        for num in nums:
            if num in nums:
                values.remove(num)
            else:
                values.add(num)
        return values.items()
        