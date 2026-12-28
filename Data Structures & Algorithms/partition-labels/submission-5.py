class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        sol = []
        last = {}
        for i, val in enumerate(s):
            last[val] = i
        j = 0
        while j < len(s):
            i = j + 1
            end = last[s[j]]
            while i < end:
                end = max(end, last[s[i]])
                i += 1
            sol.append(end - j + 1)
            j = end + 1
        return sol

            
            
            

