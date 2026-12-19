# Check If String Is a Prefix of Array

## Problem
Given a string s and an array of strings words,
check whether s can be formed by concatenating the
first k words in the array.

Return true if it is possible, otherwise return false.

## Approach
- Initialize a pointer to track the current position in s.
- Iterate through words from left to right.
- Compare each word with the corresponding substring of s.
- If they don't match, return false.
- Move the pointer forward by the length of the matched word.
- If the pointer reaches the end of s exactly after a word,
  return true.
- If all words are processed without matching s completely,
  return false.

## Complexity
- Time: O(min(n, m))
- Space: O(1)
