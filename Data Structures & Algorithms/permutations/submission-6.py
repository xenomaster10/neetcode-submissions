class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        sol, path = [], []
        n = len(nums)
        visited = [0]*(n+1)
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
                visited[num] = 0
        dfs()
        return sol
                
