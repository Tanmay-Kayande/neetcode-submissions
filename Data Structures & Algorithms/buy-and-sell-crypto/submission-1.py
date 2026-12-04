class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = 0
        max_profit = 0
        for high in range(len(prices)):
            if prices[high] < prices[low]:
                low = high
            else:
                profit = prices[high] - prices[low]
                max_profit = max(max_profit, profit)
        return max_profit