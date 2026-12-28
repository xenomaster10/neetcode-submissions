class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 1:
            return x
        half = self.myPow(x,n//2)
        if n % 2 == 1:
            return half * half * x
        else:
            return half * half