class Solution:
    def minWindow(self, s: str, t: str) -> str:

        def check_memo(memo_s, memo_t):
            for key in memo_t:
                if memo_s.get(key, 0) < memo_t[key]:
                    return False
            return True

        sol = ""
        sol_length = math.inf
        left, right = 0, 0
        memo_s = {}
        memo_t = {}

        for ch in t:
            memo_t[ch] = memo_t.get(ch, 0) + 1

        while right < len(s):
            memo_s[s[right]] = memo_s.get(s[right], 0) + 1
            right += 1

            while check_memo(memo_s, memo_t):
                if sol_length > right - left + 1:
                    sol = s[left:right + 1]
                    sol_length = right - left + 1
                memo_s[s[left]] = memo_s.get(s[left], 0) - 1
                left += 1
        
        return sol
