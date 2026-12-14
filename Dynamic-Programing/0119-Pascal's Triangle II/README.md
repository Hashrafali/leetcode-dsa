# Pascal's Triangle II

## Problem
Given an integer rowIndex, return the rowIndex-th row
of Pascal's Triangle.
The row index starts from 0.
## Approach
- Create an array of size rowIndex + 1, filled with 1.
- Update the inner elements using the previous values.
- Traverse from right to left to avoid overwriting values
  that are still needed.
- Return the resulting row.

## Complexity
- Time: O(n²)
- Space: O(n)
