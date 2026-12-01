# LeetCode 3507 - Minimum Pair Removal to Sort Array I

## Problem
Given an integer array, repeatedly find the adjacent pair with the minimum sum and replace that pair with their sum until the array becomes non-decreasing.

Return the minimum number of operations required.
## Approach
While the array is not sorted:
1. Find the adjacent pair with the smallest sum.
2. Replace the pair with their sum.
3. Count the operation.

Stop when the array becomes non-decreasing.

## Complexity
Time: O(n²)
Space: O(n)
