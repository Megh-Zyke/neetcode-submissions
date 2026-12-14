class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        def distance_(point): 
            return ( point[0]**2 + point[1]**2 ) ** (1/2)
        
        min_heap = [(distance_(point), idx) for idx, point in enumerate(points)]
        heapq.heapify(min_heap)
        res = []

        for i in range(k):
            res.append(points[heapq.heappop(min_heap)[-1]])
        

        return res