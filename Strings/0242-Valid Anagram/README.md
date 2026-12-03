# LeetCode 242 - Valid Anagram

## Problem
Given two strings `s` and `t`, determine if `t` is an anagram of `s`.

An anagram contains the same characters with the same frequencies, but possibly in a different order.

## Approach
Count the frequency of each character in both strings.
If both strings have the same character frequencies, they are anagrams.

Python's `Counter` is used to efficiently count the characters.

## Complexity
Time: O(n)
Space: O(n)
