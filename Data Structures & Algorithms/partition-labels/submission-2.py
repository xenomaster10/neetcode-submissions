class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        visited = set([])
        sol = []
        for i in range(len(s)):
            if s[i] in visited:
                continue
            visited.add(s[i])
            j = len(s) - 1
            while s[j] == s[i]:
                j -= 1
            sol.append(j-i+1)
            i = j + 1
        return sol
            
            
            

