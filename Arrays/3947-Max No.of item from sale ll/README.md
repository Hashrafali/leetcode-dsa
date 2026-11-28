# LeetCode 3947 - Maximum Number of Items From Sale II

## Problem
Given items with factors and prices, buy items within a budget and receive additional free items according to the factor divisibility rules.
Return the maximum total number of items obtained.

## Approach
Count how many other item types each factor can provide for free.
Treat the first purchases of an item as having extra value because they can generate free items.
Process the useful purchases in increasing price order, then use the remaining budget to buy the cheapest item.

## Complexity
Time: O(n log n)
Space: O(n)
