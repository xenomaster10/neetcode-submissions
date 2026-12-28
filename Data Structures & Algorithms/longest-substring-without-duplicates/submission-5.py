class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        charSet = set()
        l, r = 0, 0
        max_lenght = 0

        while r < len(s):
            print(l,r,charSet)
            if s[r] in charSet:
                while s[r] in charSet:
                    charSet.remove(s[l])
                    l += 1
            max_lenght = max(max_lenght, r - l + 1)
            charSet.add(s[r])
            r += 1
        return max_lenght

