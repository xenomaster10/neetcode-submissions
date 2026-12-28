class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        l, r = 0, 0
        memo = {}
        max_f = 0
        sol = 0

        while r < n:
            memo[s[r]] = memo.get(s[r], 0) + 1
            max_f = max(max_f, memo[s[r]])

            while (r - l + 1) - max_f > k:
                memo[s[l]] -= 1
                l += 1

            sol = max(sol, r - l + 1)
            r += 1

        return sol