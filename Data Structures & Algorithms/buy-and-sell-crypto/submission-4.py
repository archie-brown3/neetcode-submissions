class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1 
        highest = 0

        while r < len(prices):
            print(r)
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                highest = max(profit, highest)
                print(profit, highest)
            else:
                # new lowest price found
                l = r 
            r += 1
            
        return highest
        