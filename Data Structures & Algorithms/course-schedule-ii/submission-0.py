from collections import defaultdict, deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        indegree = [0]*numCourses
        for course, preq in prerequisites:
            graph[preq].append(course)
            indegree[course] += 1
        queue = deque([i for i, indeg in enumerate(indegree) if indeg == 0])
        sol = []
        while queue:
            u = queue.popleft()
            sol.append(u)
            for child in graph[u]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    queue.append(child)       
        return sol if sum(indegree) == 0 else [] 
