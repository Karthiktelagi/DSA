from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        min_price = min(price for _, price in items)

        # Step 1: Count frequency of each factor
        freq = [0] * (n + 1)
        for factor, _ in items:
            freq[factor] += 1

        # Step 2: Count multiples for each factor using a harmonic sieve
        mult_count = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] > 0:
                total_mults = 0
                for m in range(f, n + 1, f):
                    total_mults += freq[m]
                mult_count[f] = total_mults

        # Step 3: Sort items by price and greedily buy 2-for-1 bundles
        items.sort(key=lambda x: x[1])
        total_items = 0

        for factor, price in items:
            if price >= 2 * min_price or budget < price:
                break
            gain = mult_count[factor] - 1
            if gain > 0:
                take = min(gain, budget // price)
                total_items += 2 * take
                budget -= take * price

        # Step 4: Spend remaining budget on the cheapest item
        total_items += budget // min_price
        return total_items