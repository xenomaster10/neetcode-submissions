class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        memoS, memoT = {},{}

        for i in range(len(s)):
            memoS[s[i]] = memoS.get(s[i],0)+1
            memoT[t[i]] = memoT.get(t[i],0)+1

        return memoS == memoT
        
            