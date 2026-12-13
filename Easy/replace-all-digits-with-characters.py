# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(n)

class Solution:
    def replaceDigits(self, s: str) -> str:
        # Define the shift function
        shift = lambda c, x: chr(ord(c) + x)

        # Iterate the string
        result = []
        for c in s:
            # If the current character is not a digit
            if not c.isdigit():
                # Append it directly to the new string
                result.append(c)
                continue
            
            # Otherwise, append the shifted previous character to the new string
            replacement = shift(result[-1], int(c))
            result.append(replacement)
        
        # Finally, return the resulting string
        return "".join(result)
