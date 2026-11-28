class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n+1)
        min_price = float('inf')
        for fact, price in items:
            freq[fact] += 1
            min_price = min(min_price, price)
        
        multiples = [0] * (n+1)
        for f in range(1, n+1):
            if freq[f] > 0:
                for m in range(f, n+1, f):
                    multiples[f] += freq[m]
        items.sort(key = lambda x: x[1])

        ans = budget // min_price
        tot_copy, spent = 0, 0
        for fact, price in items:
            if price > 2 * min_price:
                break
            freebies = multiples[fact] - 1
            if freebies <= 0:
                continue
            copies = min(freebies, (budget-spent) // price)
            if copies == 0:
                break
            spent += copies * price
            tot_copy += copies * 2
            ans = max(ans, tot_copy + (budget-spent) // min_price)
        return ans