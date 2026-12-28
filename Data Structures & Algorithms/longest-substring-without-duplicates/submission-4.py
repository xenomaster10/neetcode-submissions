class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_pos = {}
        for i in range(len(s)):
            if s[i] not in char_pos:
                char_pos[s[i]] = []  # Initialize an empty list for new characters
            char_pos[s[i]].append(i)  # Append the current index to the list
        min_dist = 0
        for key in char_pos:
            char_pos[key].append(len(s))
            for i in range(len(char_pos[key])-1):
                min_dist = max(min_dist, char_pos[key][i+1] - char_pos[key][i])
        return min_dist if min_dist else len(s)
