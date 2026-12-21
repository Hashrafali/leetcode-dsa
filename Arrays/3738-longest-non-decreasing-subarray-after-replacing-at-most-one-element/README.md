# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

## Problem
Given an integer array nums, we can replace at most one element with any integer value.

Return the length of the longest contiguous non-decreasing subarray possible after the replacement.

## Approach
1. Create a left array where left[i] stores the longest non-decreasing subarray ending at index i.
2. Create a right array where right[i] stores the longest non-decreasing subarray starting at index i.
3. Initially, every position has a length of 1.
4. Try replacing each element:
   - Extend the left subarray.
   - Extend the right subarray.
   - Join both sides if nums[i-1] <= nums[i+1].
5. Return the maximum length.

## Complexity
- Time: O(n)
- Space: O(n)
