# Author: Runar Fosse
# Time complexity: O(1)
# Space complexity: O(1)

class Solution:
    def canAliceWin(self, n: int) -> bool:
        # Using analytical solution

        # Compute the total number of valid rounds
        rounds = (21 - sqrt(441 - 8 * n)) // 2

        # If rounds is odd, Alice played last!
        return rounds % 2 == 1


# The total number of stones that can be removed in x rounds is equal to the sum
# over the first x integers from 10 and downwards.
# 10 + 9 + ... + (10 - (x - 1)) = x * (10 + 11 - x) // 2
#                               = x * (21 - x) // 2

# We want to find how many rounds x we can have.
# I.e. we need to find the largest x with x * (21 - x) // 2 <= n:

# x * (21 - x) // 2 <= n
# x * (21 - x) <= 2 * n
# -x^2 + 21x - 2 * n <= 0

# Use the quadratic formula to find the roots:
# ((-21) +- sqrt(21^2 - 4 * (-1) * (-2n))) / (2 * (-1))
# 21 / 2 +- sqrt(441 - 8n) / (-2)
# 21 / 2 -+ sqrt(441 - 8n) / 2

# We can only have at most 10 rounds, so we take the smaller root.
# x = 21/2 - sqrt(441 - 8n) / 2
# x = (21 - sqrt(441 - 8n)) / 2

# x can also only take integer forms, so we round down to find the last viable round!