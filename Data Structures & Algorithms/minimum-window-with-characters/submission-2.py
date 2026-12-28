import math

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        def check_memo(memo_s, memo_t):
            # Check if all required characters are satisfied
            for key in memo_t:
                if memo_s.get(key, 0) < memo_t[key]:
                    return False
            return True

        if not t or not s:  # Handle edge cases
            return ""

        sol = ""
        sol_length = math.inf
        left, right = 0, 0
        memo_s = {}
        memo_t = {}

        # Populate `memo_t` with the frequency of characters in `t`
        for ch in t:
            memo_t[ch] = memo_t.get(ch, 0) + 1

        while right < len(s):
            # Expand the window by including the character at `right`
            memo_s[s[right]] = memo_s.get(s[right], 0) + 1
            right += 1

            # Contract the window from the left while valid
            while check_memo(memo_s, memo_t):
                # Update the result if the current window is smaller
                if sol_length > right - left:
                    sol = s[left:right]
                    sol_length = right - left

                # Remove the leftmost character and move `left` forward
                memo_s[s[left]] = memo_s.get(s[left], 0) - 1
                left += 1

        return sol
