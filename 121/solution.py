# 121. Best Time to Buy and Sell Stock


def max_profit(prices: list[int]) -> int:
    left = prices[0]
    profit = 0

    for right in prices[1:]:
        left = min(left, right)

        profit = max(profit, right - left)

    return profit
