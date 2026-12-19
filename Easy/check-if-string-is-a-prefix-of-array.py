# Author: Runar Fosse
# Time complexity: O(mn)
# Space complexity: O(1)

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        # Using two pointer
        n = len(s)

        # Keep track of how far we've matched the current string
        i = 0
        
        # Iterate every word
        for word in words:
            # If the word is not equal to the current remaining string's prefix
            matches = True
            for j in range(len(word)):
                if i >= n or s[i] != word[j]:
                    matches = False
                    break
                i += 1
            
            # Then it cannot be a prefix string of words
            if not matches:
                break

            # If we've iterated the whole word
            if i == n:
                # Then it is a prefix string of words
                return True
        
        # If the loop terminates, the string is not a prefix string of words
        return False
