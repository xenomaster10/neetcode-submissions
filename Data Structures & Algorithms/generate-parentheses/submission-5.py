from typing import List

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        sol = []

        def backtrack(openB, closedB, temp):
            if openB == closedB == n:
                sol.append(temp)
                return
            
            if openB < n:
                backtrack(openB + 1, closedB, temp + "(")
            if closedB < openB:
                backtrack(openB, closedB + 1, temp + ")")
        
        backtrack(0, 0, "")
        return sol
