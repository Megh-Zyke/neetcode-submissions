class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        stones_ = [-n for n in stones]

        heapq.heapify(stones_)

        while len(stones_) > 1: 
            val1 = -heapq.heappop(stones_) 
            val2 = -heapq.heappop(stones_)
            if val1 == val2:
                continue
            else:
                heapq.heappush(stones_,-abs(val1-val2))
 
        if len(stones_) == 1 : 
            return -stones_[0]
        else:
            return 0

            
