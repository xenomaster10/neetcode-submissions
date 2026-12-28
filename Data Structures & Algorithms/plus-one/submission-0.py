class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1
        for pos in range(len(digits)-1, -1,-1):
            num = digits[pos] + carry
            carry, digit = num // 10, num % 10
        return [1] + digits if carry else digits