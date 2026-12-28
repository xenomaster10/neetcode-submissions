class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        pos_speed = sorted(zip(position, speed), reverse = True)
        times = ([(a - b)/c for a,b,c in zip([target]*n, position, speed)])
        stack = []
        sol = [0]*n
        print(times)
        for i in range(n):
            while stack and times[i] > times[stack[-1]]:
                sol[stack[-1]] = i - stack[-1]
                stack.pop()
            stack.append(i)
        print(sol)
        return sum(sol) + 1
            
