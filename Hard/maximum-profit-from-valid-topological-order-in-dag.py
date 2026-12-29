# Author: Runar Fosse
# Time complexity: O(n2^n)
# Space complexity: O(2^n)

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Using dynamic programming
        self.n, self.score = n, score
        self.all = (1 << n) - 1

        # First, encode each node's predecessors as a bitmask
        self.predecessors, isolated = [0] * n, set(range(n))
        for a, b in edges:
            self.predecessors[b] |= 1 << a

            # And keep strictly isolated nodes in a set
            isolated.discard(a)
            isolated.discard(b)
        
        # Isolated nodes can be greedily picked in ascending order of their scores,
        # therefore sort them and introduce an artifical ordering in their nodes
        isolated = sorted(isolated, key=lambda node: score[node])
        for a, b in pairwise(isolated):
            self.predecessors[b] |= 1 << a

        # And return the maximum profit from all topological orderings over the DAG
        return self.opt(0)

    @functools.cache
    def opt(self, mask: int) -> int:
        # Return base case if we've visited all the nodes
        if mask == self.all:
            return 0
        
        # Otherwise, get the current iteration 
        iteration = mask.bit_count() + 1
        
        # Iterate all unvisited nodes
        maximum, remaining = 0, mask ^ self.all
        while remaining:
            # Extract the lowest set bit
            bit = remaining & -remaining
            remaining ^= bit
            node = bit.bit_length() - 1

            # Skip processing if any predecessor of this node is unvisited
            if mask & self.predecessors[node] != self.predecessors[node]:
                continue

            # Otherwise, compute the maximum profit
            profit = iteration * self.score[node] + self.opt(mask | bit)
            maximum = max(profit, maximum)
        
        # Finally, returning this mask's maximum possible profit
        return maximum


# opt(mask) - The maximum possible proft achievable over all topological orders,
#             given we've previously visited nodes represented as bits in the bitmask.

# Base case:
# opt(2^n - 1) = 0

# Recurrence:
# opt(mask) = max(
#                   iteration * score[node] + opt(mask | bit)
#                   for each set bit node in remaining
#                   if mask & precedessor[node] == predecessor[node]
#               )
#           where iteration = mask.bit_count() + 1
#                 remaining = mask ^ ((1 << n) - 1)
#                 bit = 1 << node

# No. states = 2^n
# Time complexity per state -> O(n)         (if using Linked List for sources)
# Total time complexity => O(n2^n)