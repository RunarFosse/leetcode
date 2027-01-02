# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def secondHighest(self, s: str) -> int:
        # Iterate the string
        largest = (-1, -1)
        for c in s:
            # If it is not a digit, skip it
            if not c.isdigit():
                continue
            
            # Otherwise, store the two largest digits
            digit = int(c)
            if digit > largest[0]:
                largest = (digit, largest[0])
            elif digit != largest[0] and digit > largest[1]:
                largest = (largest[0], digit)
        
        # Finally, return the second largest digit in the string, if it exists
        return largest[1]
