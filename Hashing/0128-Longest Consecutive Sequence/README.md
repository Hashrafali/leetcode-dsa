# LeetCode 128 - Longest Consecutive Sequence

## Problem
Given an unsorted array of integers, return the length of the longest consecutive elements sequence.

The sequence must contain consecutive integers and can appear in any order in the array.

## Approach
Store all numbers in a set for O(1) average-time lookup.

For each number, check if it is the beginning of a sequence by verifying that `num - 1` does not exist.

If it is a starting number, keep checking consecutive numbers and count the sequence length.

Track the maximum sequence length found.

## Complexity
Time: O(n)
Space: O(n)
