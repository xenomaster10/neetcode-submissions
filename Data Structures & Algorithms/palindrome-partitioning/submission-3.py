class Solution:
    def partition(self, s: str) -> List[List[str]]:
        sol, path = [], []
        def dfs(i):
            if i == len(s):
                sol.append(path.copy())
                return
            for j in range(i,len(s)):
                curr = s[i:j+1]
                if curr == curr[::-1]:
                    path.append(curr)
                    dfs(j+1)
                    path.pop()

        dfs(0)
        return sol
