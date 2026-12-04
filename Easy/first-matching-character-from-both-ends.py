# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # Iterate the string
        n = len(s)
        for i in range(n):
            # If we find a character that is equal on both ends, return the index
            if s[i] == s[n - i - 1]:
                return i
        
        # Otherwise, there exists no such index
        return -1
