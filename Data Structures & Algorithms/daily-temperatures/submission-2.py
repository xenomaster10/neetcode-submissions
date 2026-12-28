class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        stack = []
        sol = [0]*n

        for i in range(n):
            while stack or temperatures[stack[-1]] < temperatures[i]:
                sol[stack[-1]] = i - stack[-1]
                stack.pop()
            stack.append(i)
        return sol


