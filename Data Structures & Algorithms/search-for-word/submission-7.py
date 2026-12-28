class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        r, c = len(board), len(board[0])
        visited = set()
        def dfs(i, j, k):
            if k == len(word):
                return True
            if board[i][j] != word[k]:
                return
            visited.add((nr, nc))
            for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                nr, nc = i + dr, j + dc
                if 0 <= nr < r and 0 <= nc < c and (nr, nc) not in visited:
                    if dfs(nr, nc, k + 1):
                        return True
            visited.remove((nr, nc))

        for i in range(r):
            for j in range(c):
                if dfs(i, j, 0):
                    return True
        return False