# LeetCode 3884 - First Matching Character From Both Ends

## Problem
Given a string `s`, return the smallest index `i` where `s[i]` equals `s[n - i - 1]`.

If no matching position exists, return -1.

## Approach
Compare characters from opposite ends of the string.

Start from index 0 and compare `s[i]` with `s[n - i - 1]`.

If both characters match, return the current index immediately.

Continue until reaching the middle.
If no match is found, return -1.

## Complexity
Time: O(n)
Space: O(1)
