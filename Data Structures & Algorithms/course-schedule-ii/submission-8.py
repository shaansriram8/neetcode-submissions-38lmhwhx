class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #[a, b] -> a requires b first
        degree = [0] * numCourses
        queue = deque()
        adj = [[] for _ in range(numCourses)]
        res = []
        for a, b in prerequisites:
            adj[b].append(a)
            degree[a] +=1
        
        for ind, deg in enumerate(degree):
            if deg == 0:
                queue.append(ind)
        
        while queue:
            course = queue.popleft()
            res.append(course)
            for neighbor in adj[course]:
                degree[neighbor] -=1
                if degree[neighbor] == 0:
                    queue.append(neighbor)
        
        return res if len(res) == numCourses else []
        

        