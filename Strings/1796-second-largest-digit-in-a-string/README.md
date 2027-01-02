# 1796. Second Largest Digit in a String

## Problem
Given an alphanumeric string s, return the second largest
distinct numerical digit that appears in the string.

If a second largest digit does not exist, return -1.

## Approach
1. Initialize largest and second_largest to -1.
2. Traverse each character in the string.
3. Skip characters that are not digits.
4. Convert each digit character into an integer.
5. If the digit is greater than largest:
   - Move largest into second_largest.
   - Update largest.
6. Otherwise, if the digit is smaller than largest
   but greater than second_largest, update second_largest.
7. Return second_largest.

## Complexity
- Time: O(n)
- Space: O(1)
