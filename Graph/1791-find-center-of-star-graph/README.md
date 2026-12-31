# 1791. Find Center of Star Graph

## Problem
Given an undirected star graph with n nodes and n - 1 edges,
find and return its center node.

The center node is connected to every other node.
## Approach
1. Take the first two edges.
2. Find the common node between them.
3. That common node is the center of the star graph.
4. Return the center node.

## Complexity
- Time: O(1)
- Space: O(1)
