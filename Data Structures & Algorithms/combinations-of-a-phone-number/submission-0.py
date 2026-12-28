class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mapping = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"]
        }
        path = ""
        sol =[]
        def dfs(i):
            if i == len(digits):
                sol.append(path)
                return
            for ch in mapping[digits[i]]:
                path += ch
        
        dfs(0)
        return sol

