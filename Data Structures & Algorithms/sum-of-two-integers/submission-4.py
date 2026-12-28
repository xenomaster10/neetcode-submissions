class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry = ((a & b) << 1)
        sol = 0
        while carry:
            carry = ((sol & carry) << 1)
            sol = a ^ b ^ carry
        return sol