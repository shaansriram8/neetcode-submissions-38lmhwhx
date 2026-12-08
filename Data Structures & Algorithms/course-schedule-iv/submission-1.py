from collections import deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        #[a, b] : a->b
        answer = []
        indirect = [set() for _ in range(numCourses)]
        degrees = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        queue = deque()

        for a, b in prerequisites:
            degrees[b] +=1 #for every a, degree of b += 1
            adj[a].append(b) #who to decrement a degree from when it comes time

        for course, degree in enumerate(degrees):
            if degree == 0:
                queue.append(course)
        
        while queue:
            node = queue.popleft()
            for neighbor in adj[node]:
                indirect[neighbor] |= indirect[node] | {node}
                degrees[neighbor] -=1
                if degrees[neighbor] == 0:
                    queue.append(neighbor)
        
        for u, v in queries:
            if u in indirect[v]:
                answer.append(True)
            else:
                answer.append(False)

        return answer

        
        

            