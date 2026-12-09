# 3Sum

## Problem
Find all unique triplets in an array whose sum is equal to zero.
The result must not contain duplicate triplets.

## Approach
- Sort the array to make duplicate handling easier.
- Fix one element using a loop.
- Use left and right pointers to find the remaining two elements.
- If the sum is less than zero, move the left pointer forward.
- If the sum is greater than zero, move the right pointer backward.
- If the sum is zero, add the triplet and skip duplicate values.
- Stop early when the fixed element becomes positive.

## Complexity
- Time: O(n²)
- Space: O(1) auxiliary space, excluding sorting and output.
