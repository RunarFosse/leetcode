# Author: Runar Fosse
# Time complexity: O(m + n)
# Space complexity: O(n)

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        n = len(nums)
        
        # Store the index of each value in the original array
        indices = {nums[i]: i for i in range(n)}

        # Iterate and apply the operations
        for (replace, replacement) in operations:
            indices[replacement] = indices.pop(replace)
        
        # Finally, reconstruct and return the resulting array
        result = [0] * n
        for num, i in indices.items():
            result[i] = num
        
        return result
