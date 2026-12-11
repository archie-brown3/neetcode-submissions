class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1 
        highest = 0 

        while r < len(prices):
            if prices[r] > prices[l]:
                profit = prices[r] - prices[l]
                highest = max(highest, profit )
            else:
                l = r  # the 'lowest' price so far 
            r += 1
                     
        return highest 

        # 5,1,5,6,7,1,10
        # 