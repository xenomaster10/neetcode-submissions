class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        sol, path = [], []
        n = len(nums)
        visited = [0]*(n+10000)
        def dfs():
            if len(path) == n:
                sol.append(path.copy())
                return
            for num in nums:
                if visited[num]:
                    continue
                path.append(num)
                visited[num] = 1
                dfs()
                path.pop()
        dfs()
        return sol
                
