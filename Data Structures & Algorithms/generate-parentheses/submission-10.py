class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        sol = []
        def dfs(i, opened, path):
            if i == 2*n:
                sol.append(path)
                return
            if opened < n:
                dfs(i+1, opened+1, path + "(")
                path = path[:-1]
            if opened > 0:
                dfs(i+1, opened-1, path + ")")
        dfs(0,0,"")
        return sol
        