# LeetCode 66 - Plus One

## Problem
Given a large integer represented as an array of digits, increment the integer by one and return the resulting array of digits.

## Approach
Traverse the digits from right to left.
* If the current digit is less than 9, increment it and return the array.
* If the digit is 9, change it to 0 and continue carrying one to the previous digit.
* If all digits are 9, insert 1 at the beginning of the array.

## Complexity
Time: O(n)
Space: O(1) auxiliary space
