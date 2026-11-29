# LeetCode 56 - Merge Intervals

## Problem
Given an array of intervals, merge all overlapping intervals.
## Approach
Sort the intervals by their starting value.
Add the first interval to the result.
For each remaining interval, compare its start with the end of the last interval in the result.
If they overlap, merge them by updating the end value.
Otherwise, add the interval to the result.

## Complexity
Time: O(n log n)
Space: O(n)
