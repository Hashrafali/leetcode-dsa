# Subsequence After One Replacement

## Problem
You are given two strings s and t.
You can replace at most one character in s with any lowercase English letter.
Return true if s can become a subsequence of t after at most one replacement.
## Approach
- Use two pointers to track how many characters of s can be matched.
- Track one matching state without using a replacement.
- Track another matching state allowing one replacement.
- Scan t from left to right.
- Match characters when possible.
- If needed, use the replacement to match one additional character.
- Return true if all characters of s can be matched.

## Complexity
- Time: O(n + m)
- Space: O(1)
