# Path with Maximum Probability

## Problem
Given an undirected weighted graph, find the path from
start_node to end_node with the maximum probability of success.
The probability of a path is calculated by multiplying
the probabilities of all its edges.
Return 0 if no path exists.
## Approach
- Build an adjacency list representing the graph.
- Initialize the starting node's probability to 1.
- Initialize all other nodes' probabilities to 0.
- Use a max heap to process the node with the highest
  probability first.
- Calculate the new probability for each neighboring node.
- If the new probability is greater than its previous
  probability, update it and push it into the heap.
- Return the maximum probability of the destination node.

## Complexity
- Time: O((V + E) log V)
- Space: O(V + E)
