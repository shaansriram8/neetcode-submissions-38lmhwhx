from collections import deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        res = []
        degree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        indirect = [set() for _ in range(numCourses)]
        queue = deque()
        for a, b in prerequisites:
            degree[b] +=1
            adj[a].append(b)
        
        for course, deg in enumerate(degree):
            if deg == 0:
                queue.append(course)

        while queue:
            course = queue.popleft()
            for neighbor in adj[course]:
                indirect[neighbor] |= indirect[course] | {course}
                degree[neighbor] -=1
                if degree[neighbor] == 0:
                    queue.append(neighbor)
        for u, v in queries:
            if u in indirect[v]:
                res.append(True)
            else:
                res.append(False)
        return res
