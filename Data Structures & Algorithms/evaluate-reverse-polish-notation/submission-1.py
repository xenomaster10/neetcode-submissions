class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for ch in tokens:
            if int(ch):
                stack.append(ch)
            else:
                a = stack.pop()
                b = stack.pop()
                if ch == "+":
                    stack.append(b + a)
                elif ch == "-":
                    stack.append(b - a)
                elif ch == "*":
                    stack.append(b * a)
                else:
                    stack.append(b // a)
        return stack[-1]
                