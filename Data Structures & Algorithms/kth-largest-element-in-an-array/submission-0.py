class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        res = [nums[0]] 
        heapq.heapify(res)
        for i in range(1, len(nums)): 
            heapq.heappush(res , nums[i])
            if len(res) > k : 
                heapq.heappop(res)
            
        return res[0]
