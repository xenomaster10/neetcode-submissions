class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        symb = ["+", "-", "*", "/"]
        for ch in tokens:
            if ch not in symb:
                stack.append(int(ch))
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
                    stack.append(int(float(b) / a))
        return stack[-1]
                