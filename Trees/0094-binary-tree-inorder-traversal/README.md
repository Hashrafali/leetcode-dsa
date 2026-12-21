# 94. Binary Tree Inorder Traversal

## Problem
Given the root of a binary tree, return the inorder traversal of its nodes' values.

Inorder traversal follows this order:
1. Left subtree
2. Root node
3. Right subtree

## Approach
1. Initialize an empty stack and result list.
2. Move towards the leftmost node, pushing each node onto the stack.
3. When there is no left child, pop a node from the stack.
4. Add its value to the result.
5. Move to its right child and repeat.
6. Return the result.

## Complexity
- Time: O(n)
- Space: O(h), where h is the tree height.
