class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        leftSum = nums
        rightSum = nums
        for i in range(1,n-1):
            leftSum[i-1] *= nums[i]
            rightSum[i+1] *= nums[-i-1]
        print(rightSum)