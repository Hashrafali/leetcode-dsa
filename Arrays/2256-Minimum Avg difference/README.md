# LeetCode 2256 - Minimum Average Difference

## Problem
Given an integer array, find the index where the absolute difference between the average of the left subarray and the right subarray is minimum.
Both averages must use integer division.
If multiple indices have the same minimum difference, return the smallest index.
## Approach
Calculate the total sum of the array.

Traverse the array while maintaining a running prefix sum.
For every index:
- Calculate the left average using the prefix sum.
- Calculate the right sum by subtracting the prefix sum from the total sum.
- Calculate the right average.
- Find the absolute difference between both averages.
- Update the answer if the difference is smaller.

If the right subarray is empty, its average is 0.

## Complexity
Time: O(n)
Space: O(1)
