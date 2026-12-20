# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(n)

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # Using monotonic stack
        n = len(nums)

        # Keep track of adjacent minimum and maximum values in monotonic stacks
        minimums, maximums = [], []

        # Iterate the numbers
        result = 0
        for right in range(n + 1):
            # Populate the maximum monotonic stack
            while maximums and (right == n or nums[maximums[-1]] <= nums[right]):
                # Compute how many adjacent numbers the popped number is larger than
                pivot = maximums.pop()
                left = maximums[-1] if maximums else -1

                # And use this to help compute the sum of all subarray ranges
                occurrences = (pivot - left) * (right - pivot)
                result += nums[pivot] * occurrences
            maximums.append(right)

            # Also populate the minimum monotonic stack
            while minimums and (right == n or nums[minimums[-1]] >= nums[right]):
                pivot = minimums.pop()
                left = minimums[-1] if minimums else -1
                occurrences = (pivot - left) * (right - pivot)
                result -= nums[pivot] * occurrences
            minimums.append(right)
        
        # Finally, return the sum of all subarray ranges
        return result


# The sum of all subarray ranges can be written like this:
# result = sum_i(max_i - min_i) = sum_i(max_i) - sum_i(min_i)
# where max_i is the maximum element of subarray i, min_i is the minimum.

# This requires O(n^2) computation, but instead, we can focus on how many subarrays
# each number nums[j] is a minimum/maximum of.

# For the minimum, we can iterate the array, storing a minimum monotonic stack.
# Once an element i is popped off the stack (replaced) by an element j we can infer
# two things:
# 1. The element i is smaller than every element between i and the next stack element
# 2. The element i is smaller than every element between i and j

# This means, that once an element is popped off the stack, we know how many subarrays
# this element i is the minimum of as the product of these two counts!
# Allowing us to compute sum_i(min_i) where min_i is the element i in O(1), as:
# nums[i] * (i - next_element) * (j - i)

# Doing this for every element in the array, adding for the maximums, subtracting
# for the minimums, and we have our sum of subarray ranges in O(n)!