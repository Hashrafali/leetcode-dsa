# Find All Groups of Farmland

## Problem
Given a binary matrix, find all rectangular groups of farmland.
Each group must be represented by its top-left and bottom-right
coordinates.
Return each group as [r1, c1, r2, c2].
## Approach
- Traverse the matrix row by row and column by column.
- Identify the top-left corner of each farmland group.
- A top-left corner has no farmland directly above or to its left.
- From that position, move downward to find the bottom row.
- Move rightward to find the rightmost column.
- Store the four coordinates in the result.
- Return the result.

## Complexity
- Time: O(m * n)
- Space: O(1) auxiliary space, excluding output.
