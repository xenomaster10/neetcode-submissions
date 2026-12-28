class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        sol, path = [], []
        candidates.sort()
        total = 0
        n = len(candidates)
        def dfs(i, total):
            if i == n or total + candidates[i] > target:
                return
            if total + candidates[i] == target:
                sol.append(path.copy())
                return
            path.append(candidates[i])
            total += candidates[i]
            dfs(i+1, total)
            last = path.pop()
            total -= candidates[i]
            while i < len(candidated) and candidates[i] == last:
                i+=1
            dfs(i, total)
        dfs(0, 0)
        return sol

            
            
