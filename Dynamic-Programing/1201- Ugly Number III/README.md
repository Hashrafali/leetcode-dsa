# LeetCode 1201 - Ugly Number III

## Problem
Given four integers `n`, `a`, `b`, and `c`, return the nth positive integer that is divisible by `a`, `b`, or `c`.

## Approach
* Use binary search on the possible value of the nth ugly number.
* For a given value `x`, count how many numbers from `1` to `x` are divisible by `a`, `b`, or `c`.
* Use the inclusion-exclusion principle with LCM values to avoid counting numbers multiple times.
* If the count is at least `n`, search the left half.
* Otherwise, search the right half.

## Complexity
Time: O(log(2 × 10^9))
Space: O(1)
