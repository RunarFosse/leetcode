# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        # Using dynamic programming
        n = len(nums)

        # Initialize the DP base case values
        current, replaced, previousCurrent = 1, 1, 0

        # Then iterate the array
        opt = 1
        for i in range(1, n):
            # First, compute the current iteration's replaced length
            tempReplaced = 2
            if nums[i] >= nums[i - 1]:
                tempReplaced = replaced + 1
            if i >= 2 and nums[i] >= nums[i - 2]:
                tempReplaced = max(previousCurrent + 2, tempReplaced)
            replaced = tempReplaced

            # Then, store the current longest non-decreasing subarray
            opt = max(current + 1, replaced, opt)

            # And update the current iteration's non-replaced length
            previousCurrent = current
            current = (current + 1) if nums[i] >= nums[i - 1] else 1
        
        # Finally return the longest non-decreasing subarray with at most one replacement
        return opt


# opt(i) - The longest non-decreasing subarray after replacing at most one element
#          existing anywhere inside nums[:i + 1].

# Also:
# longest(i, replace) - The longest non-decreasing subarray ending at index i,
#                       after possibly replacing any but the last element.

# Base case:
# longest(0, _) = 1

# Recurrency:
# longest(i, False) = (longest(i - 1, False) + 1) if nums[i] >= nums[i - 1] else 1
# longest(i, True) = max(
#                    longest(i - 1, True) + 1                 if nums[i] >= nums[i - 1]
#                    longest(i - 2, False) + 2     if i >= 2 and nums[i] >= nums[i - 2]
#                    2
#                    )

# Which gives opt:

# Base case:
# opt(0) = 1

# Recurrency:
# opt(i) = max(longest(i - 1, False) + 1, longest(i, True), opt(i - 1))

# As we can always replace the last value in the array with something larger than
# any element previously occurring in the array!

# No. states = 3 * n
# Time complexity per state -> O(1)
# Total time complexity => O(n)

# We see that every element relies on the last iteration, or the second last iteration.
# By using bottom-up, iterative dynamic programming we can keep track of these variables
# and reduce the total space complexity to O(1)!