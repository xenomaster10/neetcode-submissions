class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        for char in s:
            if char in t:
                t.remove(char)
        return len(t)==0