# LeetCode 416 - Partition Equal Subset Sum

## Problem
Given an integer array `nums`, determine if it can be divided into two subsets with equal sum.

## Approach
First calculate the total sum.
If the total sum is odd, it is impossible to divide it into two equal subsets.

The target sum is `total // 2`.

Use a boolean DP array where `dp[i]` means a subset with sum `i` can be formed.
For each number, update the DP array from right to left so that each number is used at most once.

## Complexity
Time: O(n × target)
Space: O(target)
