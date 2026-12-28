class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        memo = set([])
        for char in s:
            memo.add(char)
        print(memo)
        for char in t:
            if char in memo:
                memo.remove(char)
        return len(memo) == 0
            