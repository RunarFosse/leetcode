# Author: Runar Fosse
# Time complexity: O(nm + klog k)
# Space complexity: O(m + k)

# where k is the maximum factor

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        # Using dynamic programming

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
        
        # For each factor, count how many items we can get from the initial buy
        initials = {factor: sum(factors[factor::factor]) for factor in frequencies}
        
        # Then compute the 0/1 knapsack of the initial item buys
        buys = [balance // cheapest for balance in range(budget + 1)]

        # By iterating the items again
        for factor, price in items:
            # Skip buying this item if the cheapest yields at least as many
            if initials[factor] <= price // cheapest:
                continue
            
            # Otherwise, iterate every balance (in reverse, ensuring only 1 item buy)
            for balance in reversed(range(price, budget + 1)):
                # By either picking or skipping this item buy
                pick = buys[balance - price] + initials[factor]
                skip = buys[balance]
                buys[balance] = max(pick, skip)
        
        # Finally, return the maximum amount of items we can buy with our budget
        return buys[budget]
