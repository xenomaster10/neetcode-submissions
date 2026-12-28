class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry = ((a & b) << 1)
        sol = a ^ b
        while carry:
            carry = ((sol & carry) << 1)
            sol ^= carry
        return sol