class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry = ((a & b) << 1)
        sol = a ^ b
        while carry:
            next_sol = sol^carry
            next_carry = ((sol & carry) << 1)
            sol = next_sol
            carry = next_carry
        return sol