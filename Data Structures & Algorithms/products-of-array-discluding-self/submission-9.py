class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        sol, prod, zeroes = 1, 1, 0
        for num in nums:
            if num == 0: zeroes += 1
            sol *= num if num != 0 else 1
            prod *= num
        return [prod//x if x != 0 else sol for x in nums] if zeroes <=1 else [0 for _ in range(len(nums))]