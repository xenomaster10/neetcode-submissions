class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n not in seen or n != 1:
            n = sum([int(digit)**2 for digit in str(n)])
        return True if n == 1 else False