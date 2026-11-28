class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = 0
        high = 1
        maximum = 0
        while high < len(prices):
            if prices[high] > prices[low]:
                maximum = max(maximum, prices[high] - prices[low])
            else:
                low = high
            high += 1
        return maximum