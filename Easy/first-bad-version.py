# Author: Runar Fosse
# Time complexity: O(log n)
# Space complexity: O(1)

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # Using binary search
        left, right = 0, n
        while left < right:
            # Get the current middle element
            pivot = (left + right) // 2

            # If this is bad, search the left partition
            if isBadVersion(pivot):
                right = pivot

            # If not, search the right partition
            else:
                left = pivot + 1

        # Finally, return the first bad version of the product  
        return left
