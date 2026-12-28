class Solution:
    def checkValidString(self, s: str) -> bool:
        low = high = 0
        for val in s:
            if val == "(":
                low += 1
                high += 1
            elif val == ")":
                low -= 1
                high -= 1
            else:
                low -= 1
                high += 1
        return low <= 0 and high >= 0
