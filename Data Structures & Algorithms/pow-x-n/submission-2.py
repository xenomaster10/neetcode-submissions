class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x == 0:
            return 1
        if n == 1:
            return x
        if n//2 == 1:
            return self.myPow(self.myPow(x, n//2), 2) * x
        else:
            return self.myPow(self.myPow(x, n//2), 2)