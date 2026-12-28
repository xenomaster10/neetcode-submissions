from collections import defaultdict, deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = defaultdict(list)
        indegree = {l: 0 for w in words for l in w}
        for i in range(len(words)-1):
            w1, w2 = words[i], words[i+1]
            j = 0
            while j < len(w1) and j < len(w2) and w1[j] == w2[j]:
                j += 1
            if j == len(w2) and len(w1) > j:
                return ""
            if j != len(w1) and j != len(w2):
                graph[w1[j]].append(w2[j])
                indegree[w2[j]] += 1
        queue = deque([k for k, v in indegree.items() if v == 0])
        sol = ""
        while queue:
            u = queue.popleft()
            sol += u
            for child in graph[u]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    queue.append(child)
        return sol if sum([v for v in indegree.values()]) == 0 else ""

        
            
