from collections import defaultdict
START = "JFK"

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)
        for f, to in tickets:
            graph[f].append(to)
        for key in graph:
            sorted(graph[key],reverse = True)
        stack = [START]
        path = []
        while stack:
            u = stack[-1]
            if not graph[u]:
                path.append(stack.pop())
            else:
                stack.append(graph[u].pop())
        return reversed(path)
