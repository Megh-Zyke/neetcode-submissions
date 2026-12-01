class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0 
        l = 0
        r = l+1
        buy = prices[l]
        while r < len(prices):
            if prices[r] < buy:
                buy = prices[r]
            sell = prices[r]
            res = max(res , sell - buy)
            r += 1

        return res 
            
