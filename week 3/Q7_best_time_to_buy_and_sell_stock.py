# Best Time to Buy and Sell Stock
# Given an array of prices, find the maximum profit from one buy and one sell.
# Approach: Track the minimum price seen so far and compute potential profit at each step.
# Time Complexity: O(n) – one pass through the list.
# Space Complexity: O(1) – only a few scalar variables.

def max_profit(prices):
    if not prices:
        return 0
    min_price = prices[0]
    max_prof = 0
    for price in prices[1:]:
        # Potential profit if we sold at current price
        profit = price - min_price
        if profit > max_prof:
            max_prof = profit
        # Update min_price if current price is lower
        if price < min_price:
            min_price = price
    return max_prof

# Example usage
if __name__ == "__main__":
    example = [7, 1, 5, 3, 6, 4]
    print("Maximum Profit:", max_profit(example))
