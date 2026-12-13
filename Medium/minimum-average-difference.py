# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        # Using prefix sum
        n = len(nums)

        # Iterate the array, keeping a prefix and suffix sum
        prefix, suffix = 0, sum(nums)
        minimum = (inf, -1)
        for i in range(n):
            # Update sums
            prefix += nums[i]
            suffix -= nums[i]

            # Compute the averages
            prefix_avg = prefix // (i + 1)
            suffix_avg = suffix // (n - i - 1) if i < n - 1 else 0

            # Compute and store the smallest average difference, together with its index
            difference = abs(suffix_avg - prefix_avg)
            if difference < minimum[0]:
                minimum = (difference, i)
        
        # Finally, return the index of this minimum average difference
        return minimum[1]
