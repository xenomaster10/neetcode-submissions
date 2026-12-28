class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        path, sol = [], []
        n = len(nums)
        def dfs(i):
            if i == n:
                sol.append(path.copy())
                return
            path.append(nums[i])
            dfs(i+1)
            last = path.pop()
            while i < n and nums[i] == last:
                i += 1
            dfs(i)
        dfs(0)
        return sol