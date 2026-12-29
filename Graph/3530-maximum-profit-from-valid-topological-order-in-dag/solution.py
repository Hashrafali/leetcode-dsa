class S6+olution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        need = [0] * n

        for u, v in edges:
            need[v] |= 1 << u

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            for i in range(n):
                if mask & (1 << i):
                    continue

                if mask & need[i] == need[i]:
                    new = mask | (1 << i)
                    dp[new] = max(dp[new], dp[mask] + score[i] * pos)

        return dp[-1]
