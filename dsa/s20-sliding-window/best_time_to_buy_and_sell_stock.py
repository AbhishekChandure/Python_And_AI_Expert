"""
1. Best Time to Buy and Sell Stock
p58
LeetCode
prices[i] is a stock's price on day i.
Buy on one day and sell on a later day.
Return the maximum profit, or 0 if no profit is possible.

[7,1,5,3,6,4] returns 5: buy at 1 and sell at 6.

"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        cheapest = float("inf")
        max_profit = 0
        for price in prices:
            if price < cheapest:
                cheapest = price
            elif price - cheapest > max_profit:
                max_profit = price - cheapest
        return max_profit
