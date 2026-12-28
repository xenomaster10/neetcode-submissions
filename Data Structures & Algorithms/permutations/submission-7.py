class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        sol, path = [], []
        n = len(nums)
        visited = [0]*n
        def dfs():
            if len(path) == n:
                sol.append(path.copy())
                return
            for i, num in enumerate(nums):
                if visited[i]:
                    continue
                path.append(num)
                visited[i] = 1
                dfs()
                path.pop()
                visited[i] = 0
        dfs()
        return sol
                
