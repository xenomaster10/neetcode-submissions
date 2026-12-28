class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        memoS, memoT = {},{}
        memoS, memoT = {memoS.get(char,0) for char in s}, {memoS.get(char,0) for char in s}
        print(memoS)
        
            