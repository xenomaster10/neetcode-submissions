class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        pos_speed = sorted(zip(position, speed), reverse = True)
        times = ([(a - b)/c for a,b,c in zip([target]*n, position, speed)])
        stack = []
        sol = []
        print(times)
        for i in range(n):
            print(stack)
            stack.append(i)
            while stack and times[i] > times[stack[-1]]:
                stack.pop()
            if stack:
                sol.append(i-stack[-1])
            else:
                sol.append(0)
        print(sol)
        return sol
            
