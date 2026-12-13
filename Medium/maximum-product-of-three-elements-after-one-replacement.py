# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Using greedy

        # Iterate the array, storing the two largest absolute values
        maximums = (0, 0)
        for absolute in map(abs, nums):
            if absolute > maximums[0]:
                maximums = (absolute, maximums[0])
            elif absolute > maximums[1]:
                maximums = (maximums[0], absolute)
        
        # Multiply them together, and multiply with 10^5
        product = maximums[0] * maximums[1] * pow(10, 5)

        # This is the maximum product of any three elements after one replacement!
        return product
