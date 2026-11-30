class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adjList = defaultdict(list)
        for parent, child in edges:
            adjList[parent].append(child)
            adjList[child].append(parent)
        
        visited = set()

        def dfs(node, parent):
            if node in visited:
                return False
            
            visited.add(node)

            for child in adjList[node]:
                if child == parent:
                    continue
                
                if not dfs(child, node):
                    return False
            
            visited.add(node)
            return True
        
        return dfs(0, None) and len(visited) == n

