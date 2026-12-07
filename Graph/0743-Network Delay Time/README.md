# LeetCode 743 - Network Delay Time

## Problem
Given a network of `n` nodes and directed edges with travel times, a signal starts from node `k`.
Return the minimum time required for all nodes to receive the signal.
If some nodes cannot receive the signal, return -1.
## Approach
Build an adjacency list to represent the directed weighted graph.

Use Dijkstra's algorithm with a min-heap:
1. Initialize the distance to the starting node as 0.
2. Push the starting node into the min-heap.
3. Extract the node with the smallest travel time.
4. Update the shortest distances to its neighboring nodes.
5. Continue until the heap becomes empty.
If any node is unreachable, return -1.
Otherwise, return the maximum shortest distance.

## Complexity
Time: O((V + E) log V)
Space: O(V + E)
