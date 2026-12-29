# 3530. Maximum Profit from Valid Topological Order in DAG

## Problem
Given a Directed Acyclic Graph (DAG), each node has a score.

Process all nodes in a valid topological order.
Each node's score is multiplied by its 1-based position.

Return the maximum possible total profit.
## Approach
1. Represent the prerequisites of each node using a bitmask.
2. Create a DP array of size 2^n.
3. dp[mask] stores the maximum profit after processing
   the nodes represented by mask.
4. For every unprocessed node:
   - Check whether all its prerequisites are processed.
   - Calculate its next position.
   - Update the next DP state with the maximum profit.
5. Return the result for the full mask.

## Complexity
- Time: O(n * 2^n)
- Space: O(2^n)
