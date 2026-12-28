class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sol = []
        path = []
        total = 0
        def dfs(i,total):
            if i == len(nums) or total + nums[i] > target:
                return
            total += nums[i]
            path.append(nums[i])
            if total == target:
                sol.append(path.copy())
            else:
                dfs(i)
            total -= nums[i]
            path.pop()
            dfs(i+1)
        return dfs(0)