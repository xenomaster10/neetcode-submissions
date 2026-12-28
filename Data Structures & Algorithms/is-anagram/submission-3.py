class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        memo = {char for char in s}
        print(memo)
        for char in t:
            if char in memo:
                memo.remove(char)
        return len(memo) == 0
            