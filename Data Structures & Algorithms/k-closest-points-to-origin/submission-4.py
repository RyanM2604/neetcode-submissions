class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []

        for x, y in points:
            distance = math.sqrt(x**2 + y**2)
            heapq.heappush(heap, (-distance, (x, y)))
        
            if len(heap) > k:
                heapq.heappop(heap)
        
        for point in heap:
            res.append(point[1])
        
        return res