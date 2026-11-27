class Solution:
     def maxProfit(self, prices: List[int]) -> int:
        maxp = 0
        min = prices[0]
        for i in range (1,len(prices)):
            newp = prices[i]-min
            if newp > maxp:
                maxp = newp
            if prices[i]<min:
                min = prices[i]
        return maxp
