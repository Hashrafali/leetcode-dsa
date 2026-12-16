# Longest Non-Decreasing Subarray After Replacing at Most One Element

## Problem
Given an integer array, you can replace at most one element
with any integer value.
Return the length of the longest non-decreasing contiguous
subarray possible after the replacement.
## Approach
- Create a left array to store the longest non-decreasing
  subarray ending at each index.
- Create a right array to store the longest non-decreasing
  subarray starting at each index.
- Calculate the longest existing non-decreasing subarray.
- Consider replacing each element.
- If the elements on both sides can be connected,
  combine the left and right subarrays.
- Otherwise, extend the longer side by one.
- Return the maximum length.

## Complexity
- Time: O(n)
- Space: O(n)
