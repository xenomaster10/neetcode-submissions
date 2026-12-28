class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        n, m = len(num1), len(num2)
        # Build result in reverse order (index 0 = ones place, index 1 = tens place, etc.)
        res = [0] * (n + m)

        for i in range(n):
            d1 = ord(num1[n - i - 1]) - ord("0")
            for j in range(m):
                d2 = ord(num2[m - j - 1]) - ord("0")

                # Add product to the existing value at position i + j
                total = d1 * d2 + res[i + j]
                res[i + j] = total % 10
                res[i + j + 1] += total // 10  # Carry goes straight into the next slot

        # Remove trailing zeros (which are leading zeros once reversed)
        while len(res) > 1 and res[-1] == 0:
            res.pop()

        # Reverse and convert back to string
        return "".join(str(digit) for digit in reversed(res))