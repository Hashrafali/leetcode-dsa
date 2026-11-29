# LeetCode 200 - Number of Islands

## Problem
Given a 2D grid of `1`s (land) and `0`s (water), return the number of islands.

An island is formed by connecting adjacent land cells horizontally or vertically.

Traverse every cell in the grid.
When a land cell (`1`) is found, it represents a new island.
Use DFS to visit all connected land cells and mark them as visited by changing them to `0`.
Count each new DFS traversal as one island.

## Complexity
Time: O(m × n)
Space: O(m × n)
