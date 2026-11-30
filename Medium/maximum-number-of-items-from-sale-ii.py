# Author: Runar Fosse
# Time complexity: O(nlog n)
# Space complexity: O(n)

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        # Using greedy

        # Iterate the items
        frequencies, maximum, cheapest = defaultdict(int), 0, inf
        for factor, price in items:
            # Count frequency of items of this factor
            frequencies[factor] += 1

            # And store the maximum factor, and the cheapest item
            maximum = max(factor, maximum)
            cheapest = min(price, cheapest)

        # Turn the factors frequency dictionary into an array
        factors = [0] * (maximum + 1)
        for factor, frequency in frequencies.items():
            factors[factor] = frequency
        
        # For each factor, count how many buys per item yield a bonus item
        bonus = {factor: sum(factors[factor::factor]) - 1 for factor in frequencies}

        # Add all items with a bonus copy into a min-heap
        heap = [(price, factor) for factor, price in items if bonus[factor] > 0]
        heapify(heap)

        # And then, greedily buy the cheapest items with bonus items
        buys = 0
        while heap:
            price, factor = heappop(heap)

            # Stop if bonus purchases are dominated by cheapest item or unaffordable
            if price >= 2 * cheapest or budget < price:
                break
            
            # Then, buy as many copies with a bonus as possible
            copies = min(bonus[factor], budget // price)
            buys += 2 * copies
            budget -= copies * price
        
        # And fill up with the remaining cheapest items we can afford
        buys += budget // cheapest

        # Finally returning the maximum number of items we can obtain
        return buys
