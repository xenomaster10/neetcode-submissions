class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        memoS, memoT = {},{}
        for i in range(len(s)):
            memo[s[i]] = memoS.get(char,0)+1
            memo[t[i]] = memoT.get(char,0)+1

        return memoS == memoT
        
            