# Maximum Product of Three Elements After One Replacement

## Problem
You are given an integer array.
You must replace exactly one element with any integer between
-100000 and 100000.

Return the maximum possible product of three elements
at distinct indices after the replacement.

## Approach
- Find the two elements with the largest absolute values.
- Their product gives the maximum possible absolute pair product.
- Replace a third element with either 100000 or -100000.
- Choose the replacement sign that makes the product positive.
- Return the maximum achievable product.

## Complexity
- Time: O(n)
- Space: O(1)
