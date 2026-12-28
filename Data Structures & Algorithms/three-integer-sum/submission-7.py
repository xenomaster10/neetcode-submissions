class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sol = []
        nums.sort()
        for i, num in enumerate(nums[:-2]):
            target = -num
            left, right = i + 1, len(nums) - 1
            while left < right:
                if nums[left] + nums[right] < target:
                    left += 1
                elif nums[left] + nums[right] > target:
                    right -= 1
                elif nums[left] + nums[right] == target:
                    print(i, left, right)
                    if [nums[i], nums[left], nums[right]] not in sol:
                        sol.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
        return sol
                
