import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)

        heap = []
        heapq.heapify(heap)

        ints = list(count.keys())
        for i in range(len(ints)):
            if len(heap) < k:
                heapq.heappush(heap, (count[ints[i]], ints[i]))
            else:
                if -1 * count[ints[i]] < heap[0][0]:
                    heapq.heappushpop(heap, (count[ints[i]], ints[i]))
        
        res = []
        for i in range(len(heap)):
            res.append(heap[i][1])
        
        res.reverse()

        return res