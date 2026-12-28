from collections import defaultdict, deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        indegree = [0]*numCourses
        for course, preq in prerequisites:
            indegree[course] += 1
            graph[preq].append(course)
        queue = deque([i for i, ind in enumerate(indegree) if ind == 0])
        while queue:
            u = queue.popleft()
            for child in graph[u]:
                if not indegree[child]: #if indegree 0 we already visited
                    return False
                indegree[child] -= 1
                if not indegree[child]:
                    queue.append(child)

        return sum(indegree) == 0
        


