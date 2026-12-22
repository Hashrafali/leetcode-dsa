# 3545. Minimum Deletions for At Most K Distinct Characters

## Problem
Given a string s and an integer k, delete the minimum number of characters so that the resulting string contains at most k distinct characters.

## Approach
1. Count the frequency of every character.
2. Get all character frequencies.
3. If the number of distinct characters is already at most k, return 0.
4. Sort frequencies in ascending order.
5. Remove the least frequent characters until only k distinct characters remain.
6. Return the total number of deletions.

## Complexity
- Time: O(n + d log d)
- Space: O(d)

Here, n is the string length and d is the number of distinct characters.
