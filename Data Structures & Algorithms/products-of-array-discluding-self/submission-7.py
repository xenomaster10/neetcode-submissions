class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        sol, prod = 1, 1
        for num in nums:
            sol *= num if num != 0 else 1
            prod *= num
        return [prod//x if x != 0 else sol for x in nums]