class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        def isAnagram(s: str,t: str):
            if len(s) != len(t):
                return False
            memoS, memoT = {}, {}

            for i in range(len(s)):
                memoS[s[i]] = memoS.get(s[i],0)+1
                memoT[t[i]] = memoT.get(t[i],0)+1
            return memoT == memoS

        memo = [[strs[0]]]
        for string in strs[1:]:
            flag = True
            for i in range(len(memo)):
                if isAnagram(memo[i][0],string):
                    flag = False
                    memo[i].append(string)
                    break
            if flag:
                memo.append([string])
        return memo