# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        # Using dynamic programming
        n = len(nums)

        # Initialize the DP base case values
        current, replaced, interpolated, previousCurrent = 2, 2, 0, 1

        # Then iterate the array
        opt = 2
        for i in range(2, n):
            # First, compute the current iteration's replaced length
            tempReplaced, difference = 3, nums[i] - nums[i - 1]
            if difference == nums[i - 1] - nums[i - 2]:
                tempReplaced = replaced + 1
            if i >= 3 and difference * 2 == nums[i - 1] - nums[i - 3]:
                tempReplaced = max(interpolated + 1, tempReplaced)
            replaced = tempReplaced
            
            # Then, compute the current iteration's interpolated length
            interpolated, gap = 0, nums[i] - nums[i - 2]
            if gap % 2 == 0:
                interpolated = 3
            if i >= 3 and gap == (nums[i - 2] - nums[i - 3]) * 2:
                interpolated = previousCurrent + 2
            
            # Then, store the current longest arithmetic sequence subarray
            opt = max(current + 1, replaced, interpolated, opt)

            # And update the current iteration's non-replaced length
            previousCurrent = current
            current = (current + 1) if difference == nums[i - 1] - nums[i - 2] else 2
        
        # Finally return the longest arithmetic subarray with at most one replacement
        return opt


# opt(i) - The longest arithmetic sequence after replacing at most one element
#          existing anywhere inside nums[:i + 1].

# Also:
# longest(i, replace) - The longest arithmetic sequence ending at index i, after
#                       possibly replacing any one element but the last two elements.
# interpolated(i) - The longest arithmetic sequence ending at index i, after possibly
#                   interpolating nums[i - 1] between nums[i] and nums[i - 2].

# Base case:
# longest(1, _) = 2
# interpolated(1) = 0

# Recurrency:
# longest(i, False) | nums[i] - nums[i - 1] != nums[i - 1] - nums[i - 2] = 2
#                   | otherwise = longest(i - 1, False) + 1
# longest(i, True) = max(
#        longest(i - 1, True) + 1                  if diff == nums[i - 1] - nums[i - 2]
#        interpolated(i - 1) + 1    if i >= 3 and 2 * diff == nums[i - 1] - nums[i - 3]
#        3
#                    )
#               where diff = nums[i] - nums[i - 1]
# interpolated(i) = max(
#        longest(i - 2, False) + 2   if i >= 3 and gap == (nums[i - 2] - nums[i - 3]) * 2
#        3                                      if gap % 2 == 0
#        0
#                    )
#               where gap = nums[i] - nums[i - 2]

# Interpolating the value of nums[i - 1] in a subarray requires that:
# nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]
# => nums[i - 1] = (nums[i] + nums[i - 2]) / 2
# => nums[i - 1] = nums[i - 2] + (nums[i] - nums[i - 2]) / 2

# As every element in nums must be an integer, it is required that the
# gap = nums[i] - nums[i - 2]   is an even integer.


# Which gives opt:

# Base case:
# opt(1) = 2

# Recurrency:
# opt(i) = max(
#               longest(i - 1, False) + 1, 
#               longest(i, True), 
#               interpolated(i),
#               opt(i - 1)
#           )

# As we can always extend any valid (and unreplaced) arithmetic subarray ending
# at (i - 1) by extrapolating its next value, making every such extrapolated subarray
# ending at i also arithmetic!

# No. states = 4 * n
# Time complexity per state -> O(1)
# Total time complexity => O(n)

# We see that every element relies on current or the last two iterations.
# By using bottom-up, iterative dynamic programming we can keep track of these variables
# and reduce the total space complexity to O(1)!