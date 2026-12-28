class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        carry = ((a & b) << 1) & mask
        sol = (a ^ b) & mask

        while carry:
            next_sol = (sol ^ carry) & mask
            next_carry = ((sol & carry) << 1) & mask
            sol = next_sol
            carry = next_carry

        return ~(sol ^ mask) if sol > 0x7FFFFFFF else sol
