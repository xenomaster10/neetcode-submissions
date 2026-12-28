class TrieNode:
    def __init__(self):
        self.endOfWord = False
        self.children = {}

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endOfWord = True

    def recursiveSearch(self, word: str, node: TrieNode) -> bool:
        if not word:
            return node.endOfWord
        c = word[0]
        if c == '.':
            for child in node.children:
                if self.recursiveSearch(word[1:], node.children[child]):
                    return True
            return False
        
        if c not in node.children:
            return False
        else:
            return self.recursiveSearch(word[1:], node.children[c])

    def search(self, word: str) -> bool:
        return self.recursiveSearch(word, self.root)
