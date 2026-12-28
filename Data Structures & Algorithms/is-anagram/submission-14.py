class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        memoS, memoT = {},{}
        for char in s:
            print(char)
        memoS, memoT = {char:memoS.get(char,0)+1 for char in s}, {char:memoT.get(char,0)+1 for char in t}
        print(memoS,memoT)
        return memoS == memoT
        
            