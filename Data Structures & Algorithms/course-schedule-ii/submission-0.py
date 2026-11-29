class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjList = {i: [] for i in range(numCourses)}
        path = []

        for course, prereq in prerequisites:
            adjList[course].append(prereq)
        
        visited = set()
        completed = set()

        def dfs(node):
            if node in visited:
                return False

            if node in completed:
                return True

            visited.add(node)

            for prereq in adjList[node]:
                if not dfs(prereq):
                    return False
            
            visited.remove(node)
            completed.add(node)
            path.append(node)
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return []

        return path

        