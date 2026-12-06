class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # sell at each increase
        # buy at each decrease
        res = 0
        last = prices[0]
        for price in prices[1:]:
            if price > last:
                res += price - last
                last = price
            else:
                last = price

        return res