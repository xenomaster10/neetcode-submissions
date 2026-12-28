class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        sol = []
        def dfs(opened, closed, path):
            if opened + closed == 2*n:
                sol.append(path)
                return
            if opened < n:
                dfs(opened+1, closed, path + "(")
            if opened > closed:
                dfs(opened, closed + 1, path + ")")
        dfs(0,0,"")
        return sol
        