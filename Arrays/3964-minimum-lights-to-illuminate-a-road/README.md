# 3964. Minimum Lights to Illuminate a Road

## Problem
Given an array lights, existing bulbs illuminate a range
of positions based on their values.

You can install additional bulbs. Each new bulb illuminates
its position and the adjacent positions.

Return the minimum number of additional bulbs needed
to illuminate every position.

## Approach
1. Create a difference array to track existing bulb coverage.
2. For each working bulb, mark its illuminated range.
3. Calculate prefix sums to identify visible positions.
4. Find consecutive uncovered positions.
5. Each additional bulb can cover up to 3 consecutive
   uncovered positions.
6. Add ceil(length / 3) bulbs for each uncovered segment.

## Complexity
- Time: O(n)
- Space: O(n)
