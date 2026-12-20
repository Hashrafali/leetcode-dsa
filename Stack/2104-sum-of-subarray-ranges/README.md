# 2104. Sum of Subarray Ranges

## Problem
Given an integer array nums, calculate the sum of the ranges of all possible non-empty contiguous subarrays.

The range of a subarray is:
Maximum element - Minimum element

## Approach
1. Calculate the sum of maximum elements across all subarrays.
2. Calculate the sum of minimum elements across all subarrays.
3. Subtract the minimum contribution from the maximum contribution.
4. Use a monotonic stack to calculate each contribution efficiently.
5. Handle duplicate values carefully to avoid double counting.

## Complexity
- Time: O(n)
- Space: O(n)
