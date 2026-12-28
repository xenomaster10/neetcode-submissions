class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry = 1
        while carry:
            carry = ((a & b) << 1)
            sol = a ^ b ^ carry
        return sol