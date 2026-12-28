class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n not in seen and n != 1:
            n = sum([int(digit)**2 for digit in str(n)])
            seen.add(n)
        return n == 1