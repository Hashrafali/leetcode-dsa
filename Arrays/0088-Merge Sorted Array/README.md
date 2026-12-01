# LeetCode 88 - Merge Sorted Array

## Problem
Given two sorted integer arrays, merge `nums2` into `nums1` as one sorted array.

## Approach
Use three pointers:
- One for the end of the valid elements in `nums1`
- One for the end of `nums2`
- One for the last position of the merged array

Compare elements from the end and place the larger element at the back.
Working backwards avoids overwriting elements that still need to be processed.

## Complexity
Time: O(m + n)
Space: O(1)
