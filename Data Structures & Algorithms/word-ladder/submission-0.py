from collections import defaultdict, deque

def areSimilarWords(word1, word2):
    counter = 0
    for a, b in zip(word1, word2):
        if a != b:
            counter += 1
        if counter > 1:
            return False
    return True

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        graph = defaultdict(list)
        wordList += [beginWord]
        n = len(wordList)
        endIndex = -1
        for i in range(n):
            if wordList[i] == endWord:
                endIndex = i
            for j in range(i+1,len(n)):
                if areSimilarWords(wordList[i], wordList[j]):
                    graph[i].append(j)
                    graph[j].append(i)
        queue = deque([n-1])
        visited = set()
        sol = 1
        while queue:
            size = len(queue)
            while size > 0:
                u = queue.popleft()
                size -= 1
                for child in graph[u]:
                    if child not in visited:
                        if child == endIndex:
                            return sol 
                        queue.append(child)
                        visited.add(child)
            sol += 1

        return 0


