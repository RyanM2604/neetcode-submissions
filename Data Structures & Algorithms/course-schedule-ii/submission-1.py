class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjList = {i: [] for i in range(numCourses)}

        for course, prereq in prerequisites:
            adjList[course].append(prereq)
        
        res = []

        visited = set()
        cycle = set()

        def dfs(node):
            if node in cycle:
                return False
            
            if node in visited:
                return True
            
            cycle.add(node)

            for prereq in adjList[node]:
                if not dfs(prereq):
                    return False
                
            visited.add(node)
            cycle.remove(node)
            res.append(node)
            return True
        
        for c in range(numCourses):
            if dfs(c) == False:
                return []
        
        return res

