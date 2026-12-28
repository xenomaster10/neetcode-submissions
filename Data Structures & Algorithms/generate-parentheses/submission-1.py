class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        dp = [""]
        for i in range(n):
            tmp = set()
            for el in dp:
                if "(" + el + ")" not in tmp:
                    tmp.add("(" + el + ")")
                if el+"()" not in tmp:
                    tmp.add(el + "()")
                if "()" + el not in tmp:
                    tmp.add("()" + el)
            dp = list(tmp)
        return dp