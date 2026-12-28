class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        charSet = set()
        l, r = 0, 0
        sol = 0

        for r in range(len(s)):
            charSet.add(s[r])
            print(l)
            while len(charSet) > k:
                l += 1
                charSet.remove(s[l])
            sol = max(sol, r - l +1)
        return sol

