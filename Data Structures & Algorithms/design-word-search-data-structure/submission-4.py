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

    def recursiveSearch(self, word: str, node: TrieNode, index: int) -> bool:
        if index >= len(word):
            return node.endOfWord
        if word[index] == '.':
            for child in node.children:
                if self.recursiveSearch(word, node.children[child], index + 1):
                    return True
            return False
        
        if word[index] not in node.children:
            return False
        else:
            return self.recursiveSearch(word, node.children[word[index]], index + 1)

    def search(self, word: str) -> bool:
        return self.recursiveSearch(word, self.root, 0)
