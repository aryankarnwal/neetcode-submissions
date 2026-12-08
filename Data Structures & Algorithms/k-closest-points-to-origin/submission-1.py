import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []

        for p in points:
            dist = (p[0]**2 + p[1]**2)**(1/2)
            heapq.heappush(heap, (dist*-1, p[0], p[1]))
            
            while len(heap) > k:
                heapq.heappop(heap)
            
        
        while len(res) < k:
            tup = heapq.heappop(heap)
            res.append([tup[1], tup[2]])
        
        return res

