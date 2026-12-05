# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(n)

class Solution:
    def resultingString(self, s: str) -> str:
        # Using stack

        # Iterate the string
        stack = []
        for c in s:
            # If two characters are adjacent in the circular alphabet
            if stack and abs(ord(stack[-1]) - ord(c)) in [1, 25]:
                # Remove this pair from the result
                stack.pop()
                continue
            
            # Otherwise, append the current character to the stack
            stack.append(c)
        
        # Finally, return this resulting string
        return "".join(stack)
