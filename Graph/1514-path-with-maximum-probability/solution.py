class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:
        import heapq
        graph = [[] for _ in range(n)]

        for i in range(len(edges)):
            u, v = edges[i]
            p = succProb[i]

            graph[u].append((v, p))
            graph[v].append((u, p))

        prob = [0.0] * n
        prob[start_node] = 1.0

        heap = [(-1.0, start_node)]

        while heap:
            p, node = heapq.heappop(heap)
            p = -p

            if p < prob[node]:
                continue

            if node == end_node:
                return p

            for nei, weight in graph[node]:
                new_prob = p * weight

                if new_prob > prob[nei]:
                    prob[nei] = new_prob
                    heapq.heappush(heap, (-new_prob, nei))

        return 0.0
