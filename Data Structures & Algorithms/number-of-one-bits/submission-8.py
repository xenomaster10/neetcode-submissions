class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        for digit in bin(n)[2:]:
            res += int(digit)
        return res