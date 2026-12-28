class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        sol, path = [], ""
        def dfs(i, opened):
            if i == 2*n:
                sol.append(sol)
            if opened < n:
                path += "("
                dfs(i+1, opened+1)
                path = path[:-1]
            if opened > 0:
                path += ")"
                dfs(i+1, opened-1)
        dfs(0,0)
        return sol
        