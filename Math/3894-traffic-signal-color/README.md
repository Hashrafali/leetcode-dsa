# 3894. Traffic Signal Color

## Problem
Given the remaining time on a traffic signal, return
its color according to these rules:

- timer == 0: Green
- timer == 30: Orange
- 30 < timer <= 90: Red
- Otherwise: Invalid
## Approach
1. Check whether timer is 0 or 30.
2. Check whether timer is greater than 30 and at most 90.
3. Return "Invalid" if no condition matches.

## Complexity
- Time: O(1)
- Space: O(1)
