class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x == 0:
            return 1
        if n == 1:
            return x
        if n//2 == 1:
            return myPow(x, n//2) * x
        else:
            return myPow(x, n//2)