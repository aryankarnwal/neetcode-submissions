import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for s in stones:
            heapq.heappush(heap, s*-1)

        while len(heap) > 1:
            s1 = heapq.heappop(heap) * -1
            s2 = heapq.heappop(heap) * -1

            if s1 - s2 > 0:
                heapq.heappush(heap, (s1-s2)*-1)
        
        if len(heap) == 1:
            return heap[0] * -1
        
        return 0



        