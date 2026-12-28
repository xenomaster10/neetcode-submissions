class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i,j in enumerate(len(nums)):
            if nums[i]+nums[j] == target:
                return [i,j]
        
