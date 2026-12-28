class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        memoS, memoT = {},{}
        memoS, memoT = {char:memoS.get(char,0)+1 for char in s}, {char:memoS.get(char,0)+1 for char in s}
        print(memoS,memoT)
        return memoS == memoT
        
            