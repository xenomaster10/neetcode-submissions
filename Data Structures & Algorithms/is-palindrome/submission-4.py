class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        left, right = 0, len(s) - 1
        while left < right:
            print(s[left], s[right])
            if not s[left].isalpha() and not s[left].isnumeric():
                left += 1
                continue
            elif not s[right].isalpha() and not s[right].isnumeric():
                right -= 1
                continue
            elif s[right] != s[left]:
                return False
            left += 1
            right -= 1
        return True 