class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        leftSum = [1]*n
        rightSum = [1]*n
        for i in range(n):
            leftSum *= nums[i]
            rightSum *= nums[-i-1]
        print(rightSum)