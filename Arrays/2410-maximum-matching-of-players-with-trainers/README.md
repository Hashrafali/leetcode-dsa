# 2410. Maximum Matching of Players With Trainers

## Problem
Given two arrays, players and trainers, match players with trainers such that a player's ability is less than or equal to the trainer's capacity.

Each player and trainer can participate in at most one match.

Return the maximum number of possible matches.

## Approach
1. Sort both arrays in ascending order.
2. Use two pointers to track players and trainers.
3. If the trainer's capacity is smaller than the player's ability, skip that trainer.
4. Otherwise, create a match and move both pointers forward.
5. Return the total number of matches.

## Complexity
- Time: O(n log n + m log m)
- Space: O(n + m) for Python sorting.
