class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        from collections import defaultdict
        class Solution:
            n = len(items)

        max_factor = max(factor for factor, price in items)

        count = [0] * (max_factor + 1)

        for factor, price in items:
            count[factor] += 1
        for factor in range(1, max_factor + 1):
            for multiple in range(factor * 2, max_factor + 1, factor):
                count[factor] += count[multiple]
        for factor in range(1, max_factor + 1):
            if count[factor] > 0:
                count[factor] -= 1

        items.sort(key=lambda x: x[1])

        min_price = items[0][1]
        answer = 0

        for factor, price in items:
            if price > 2 * min_price:
                break

            if count[factor] == 0:
                continue

            copies = min(budget // price, count[factor])

            budget -= copies * price
            answer += copies * 2

        answer += budget // min_price

        return answer
