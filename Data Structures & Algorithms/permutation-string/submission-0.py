class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        memo = [0]*26
        for ch in s2[:len(s1)]:
            memo[ord(ch) - ord("a")] += 1

        memo_s1 = [0]*26
        for ch in s1:
            memo_s1[ord(ch) - ord("a")] += 1

        if memo_s1 == memo:
            return True
        
        for i in range(len(s1), len(s2)):
            memo[ord(s2[i]) - ord("a")] += 1  # Add current character
            memo[ord(s2[i - len(s1)]) - ord("a")] -= 1  # Remove the first character of the previous window
       
            if memo_s1 == memo:
                return True

        return False


            
