# Longest Arithmetic Sequence After Changing At Most One Element

## Problem
Given an integer array, you can replace at most one element
with any integer.

Find the maximum length of a contiguous subarray in which
the difference between consecutive elements is constant.
## Approach
- Build a left array storing the longest arithmetic subarray
  ending at each index.
- Build a right array storing the longest arithmetic subarray
  starting at each index.
- Consider replacing the first or last element to extend a sequence.
- For every middle element, consider replacing it.
- Check whether the replacement can extend either side.
- If both sides can be connected using an integer replacement,
  combine their lengths.
- Return the maximum length.

## Complexity
- Time: O(n)
- Space: O(n)
