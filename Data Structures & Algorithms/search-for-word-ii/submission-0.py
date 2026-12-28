class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.word = word  # Fixed: matches dfs check

        rows, cols = len(board), len(board[0])
        result = []

        def dfs(r: int, c: int, node: TrieNode) -> None:
            char = board[r][c]
            curr = node.children[char]

            if curr.word is not None:
                result.append(curr.word)  # Fixed: function call, not indexing
                curr.word = None  # Deduplicate without needing a result set

            # Mark cell as visited in-place (O(1) space, no visited list overhead)
            board[r][c] = "#"

            for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:  # Fixed: strict upper bounds
                    next_char = board[nr][nc]
                    if next_char in curr.children:
                        dfs(nr, nc, curr)

            board[r][c] = char  # Backtrack

            # Optional pruning: remove leaf Trie nodes to speed up later searches
            if not curr.children:
                node.children.pop(char, None)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)

        return result
