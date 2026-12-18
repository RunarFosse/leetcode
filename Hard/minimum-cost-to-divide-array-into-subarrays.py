# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(n)

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        # Using dynamic programming
        n = len(nums)

        # First, compute the prefix sums
        prefix_n = list(accumulate(nums, initial=0))
        prefix_c = list(accumulate(cost, initial=0))

        # Then, use the Convex Hull Trick containing the DP base case
        tree = ConvexHullTrick()
        tree.insert(0, 0)

        # Iterate every possible subarray endpoint
        for i in range(1, n + 1):
            # Computing the minimum cost of partitioning the prefix
            opt = prefix_n[i] * prefix_c[i] + k * prefix_c[n] + tree.query(prefix_n[i])

            # And updating the tree by inserting the corresponding linear function
            tree.insert(-prefix_c[i], opt - k * prefix_c[i])

        # Finally, return the last minimum cost, partitioning the whole array
        return opt

# Monotonic Convex Hull Trick implementation
class ConvexHullTrick:
    def __init__(self):
        self.functions = deque()

    def insert(self, a: int, b: int) -> None:
        # Remove all functions that can never be optimal
        while len(self.functions) >= 2:
            a1, b1 = self.functions[-2]
            a2, b2 = self.functions[-1]

            # Check whether the intersection points are increasing
            if (b2 - b1) * (a2 - a) < (b - b2) * (a1 - a2):
                break
            
            # If they aren't, remove the last function
            self.functions.pop()
        
        # And add in the current one
        self.functions.append((a, b))

    def query(self, x: int) -> int:
        # Remove functions that are no longer optimal
        while len(self.functions) >= 2:
            a1, b1 = self.functions[0]
            a2, b2 = self.functions[1]

            # If the first function is strictly better, keep it
            if a1 * x + b1 < a2 * x + b2:
                break
            
            # Else the second function remains at least as good for all future queries
            self.functions.popleft()
        
        # Returning the value of the minimum function at x
        a, b = self.functions[0]
        return a * x + b

# Let's define prefix arrays:
# prefix_n[i] = sum(nums[0] + ... + nums[i - 1])
# prefix_c[i] = sum(cost[0] + ... + cost[i - 1])

# And the shorthand computations:
# p(i) = prefix_n[i]
# c(i, j) = prefix_c[i] - prefix_c[j]               (for j < i)

# Then we have that:
# (nums[0] + nums[1] + ... + nums[r - 1] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r - 1]) =
# (prefix_n[r] + k * i) * (prefix_c[r] - prefix_c[l]) =
# (p(r) + k * i) * c(r, l) =
# p(r) * c(r, l) + (k * i) * c(r, l)

# To simplify this equation, getting rid of the subarray index i, we observe that the
# right hands of these equations for an array partitioned into 3 subarrays, with costs
# c_1, c_2, c_3, is equal to:
# k * c_1 + k * 2 * c_2 + k * 3 * c_3 =
# k * c_1 + k * (c_2 + c_2) + k * (c_3 + c_3 + c_3) =
# k * (c_1 + c_2 + c_3) + k * (c_2 + c_3) + k * c_3 =
# k * c(r_c_3, l_c_1) + k * c(r_c_3, l_c_2) + k * c(r_c_3, l_c_3)

# We know that the right side of the last partition is n, so this is equal to:
# k * c(n, l_c_1) + k * c(n, l_c_2) + k * c(n, l_c_3)

# Meaning our previous subarray cost equation can be further simplified to:
# p(r) * c(r, l) + k * c(n, l)

# From this we can define a dynamic programming recurrence:

# opt(i) - The minimum cost of a subarray partition of the subarray ending at index i

# Base case:
# opt(0) = 0

# Recurrency:
# opt(i) = min(opt(j) + p(i) * c(i, j) + k * c(n, j) for j in range(i))

# To optimize this even further, we use a Li Chao tree.
# First, extract a linear function from the DP recurrence:

# opt(i) = min(opt(j) + p(i) * c(i, j) + k * c(n, j))              (for j in range(i))
# = min(opt(j) + prefix_n[i] * (prefix_c[i] - prefix_c[j]) + k * (prefix_c[n] - prefix_c[j]))
# = prefix_n[i] * prefix_c[i] + k * prefix_c[n] + 
#    min(prefix_n[i] * (-prefix_c[j]) + opt(j) + k * (-prefix_c[j]))

# To use a Li Chao tree, we need a linear function to minimize over, on the form:
# f = ax + b

# Defining prefix_n[i] as x_i, we have that in the minimization:
# a = (-prefix_c[j])
# b = opt(j) + k * (-prefix_c[j])

# Using this, we can compute the minimum cost to divide the array into subarrays!

# Since all elements of nums and cost are positive, we observe that:
# The slopes, given by a = -prefix_c[j], are strictly decreasing
# The queries, given by x = prefix_n[i], are strictly increasing

# Then we can instead use the Convex Hull Trick with a double-ended queue!