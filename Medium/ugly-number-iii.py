# Author: Runar Fosse
# Time complexity: O(log n + log a + log b + log c)
# Space complexity: O(1)

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Using binary search

        # Compute the least common multiple between all divisors
        ab, ac, bc, abc = lcm(a, b), lcm(a, c), lcm(b, c), lcm(a, b, c)

        # Then, binary search over the ugly numbers
        left, right = min(a, b, c), min(a, b, c) * n
        while left < right:
            pivot = (left + right) // 2

            # Compute the number of ugly numbers less than or equal to pivot
            uglies = pivot // a + pivot // b + pivot // c

            # Using the inclusion-exclusion principle to prevent double counting
            uglies -= pivot // ab + pivot // ac + pivot // bc
            uglies += pivot // abc

            # Setting the bounds based on if we under- or overshoot n
            if uglies < n:
                left = pivot + 1
            else:
                right = pivot
        
        # Finally, return the n'th ugly number
        return left
