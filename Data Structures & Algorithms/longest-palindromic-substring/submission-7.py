class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        best_l, best_r = 0, 0
        for i in range(n-1):
            l = i
            r = i + 1
            while l >= 0 and r <= n - 1 and s[l] == s[r]:
                if r - l > best_r - best_l:
                    best_r, best_l = r, l
                l -= 1
                r += 1
            l = i - 1
            r = i + 1
            while l >= 0 and r <= n - 1 and s[l] == s[r]:
                if r - l > best_r - best_l:
                    best_r, best_l = r, l
                l -= 1
                r += 1
        return s[best_l: best_r+1]
