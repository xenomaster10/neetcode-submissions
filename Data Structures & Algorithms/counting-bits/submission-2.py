import math
class Solution:
    def countBits(self, n: int) -> List[int]:
        sol = [0]*n
        for i in range(1,n):
            sol[i] = sol[i%2**(int(math.log2(i)))] + 1
        return sol 