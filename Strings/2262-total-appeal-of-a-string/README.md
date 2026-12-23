# 2262. Total Appeal of A String

## Problem
The appeal of a string is the number of distinct characters it contains.

Given a string s, return the sum of the appeal of all its possible non-empty substrings.

## Approach
1. Maintain an array to store the last occurrence of each character.
2. Initialize all positions to -1.
3. Maintain current_sum, representing the total appeal of substrings ending at the current index.
4. For each character at index i:
   - Find its previous occurrence.
   - Add i - previous_occurrence to current_sum.
   - Update its last occurrence.
   - Add current_sum to the final answer.
5. Return the final answer.

## Complexity
- Time: O(n)
- Space: O(1), since there are only 26 lowercase letters.
