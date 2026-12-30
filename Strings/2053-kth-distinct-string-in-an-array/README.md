# 2053. Kth Distinct String in an Array

## Problem
Given an array of strings and an integer k, return
the kth distinct string in the original array order.

A distinct string is one that appears exactly once.

If fewer than k distinct strings exist, return "".
## Approach
1. Create a dictionary to count each string's frequency.
2. Traverse the original array again.
3. Check whether the current string appears exactly once.
4. Decrease k for every distinct string found.
5. When k becomes zero, return that string.
6. If no kth distinct string exists, return "".

## Complexity
- Time: O(n)
- Space: O(n)
