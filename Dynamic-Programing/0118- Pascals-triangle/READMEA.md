# Pascal's Triangle

## Problem
Given an integer numRows, generate the first numRows
of Pascal's Triangle.

Each number is the sum of the two numbers directly above it.
The first and last elements of every row are always 1.
## Approach
- Start with an empty result list.
- Generate each row one at a time.
- Every row starts and ends with 1.
- Calculate inner elements using the previous row.
- Each inner element is the sum of the two elements
  directly above it.
- Append each completed row to the result.

## Complexity
- Time: O(n²)
- Space: O(n²)
