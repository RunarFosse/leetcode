# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # Using greedy
        n = len(hamsters)

        # Iterate the positions
        i, buckets = 0, 0
        while i < n:
            # Jump over the position if there is no hamster
            if hamsters[i] == ".":
                i += 1
                continue
            
            # Otherwise, check if we can feed it to the right
            if i < n - 1 and hamsters[i + 1] == ".":
                # If so, do it, possibly feeding two hamsters
                buckets += 1
                i += 3
                continue
            
            # If not, check if we can feed it to the left
            if i > 0 and hamsters[i - 1] == ".":
                buckets += 1
                i += 1
                continue
            
            # Otherwise, we cannot feed this hamster :(
            return -1
        
        # Finally, return the number of buckets to feed all the hamsters
        return buckets
