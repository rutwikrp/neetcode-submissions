class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # dict={}
        # for i in range(len(prices)):
        #     for j in range(i+1,len(prices)):
        #         if prices[i] < prices[j]:
        #             profit= prices[j]-prices[i]
        #             dict[profit]=(i,j)

        # if not dict:
        #     return 0
        # else:
        #     return max(dict)
        min_price = float('inf')
        max_profit = 0

        for price in prices:

            min_price = min(min_price, price)

            profit = price - min_price

            max_profit = max(max_profit, profit)

        return max_profit