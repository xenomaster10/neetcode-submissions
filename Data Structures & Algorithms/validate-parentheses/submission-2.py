class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        map_list = {
            "}": "{",
            "]": "[",
            ")": "("
        }

        for ch in s:
            if ch not in map_list:
                stack.append(ch)
            elif len(stack) == 0 or stack[-1] not in map_list[ch]:
                return False
            else:
                stack.pop()
        return len(stack) == 0
            