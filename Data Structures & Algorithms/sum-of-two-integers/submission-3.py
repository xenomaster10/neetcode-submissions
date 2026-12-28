class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry = ((a & b) << 1)
        while carry:
            carry = carry = ((sol & carry) << 1)
            sol = a ^ b ^ carry
        return sol