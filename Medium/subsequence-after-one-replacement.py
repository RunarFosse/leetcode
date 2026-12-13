# Author: Runar Fosse
# Time complexity: O(m + n)
# Space complexity: O(1)

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        # Using greedy
        n, m = len(s), len(t)
        
        # If s is longer than t
        if n > m:
            # Then s cannot be or become a subsequence of t
            return False
        
        # Store the earliest indices where s is a subsequence of t, with either choice
        exact, replaced = -1, -1

        # Then iterate the array
        for c in s:
            # Find the next character match from both earliest indices
            exactNext, replacedNext = t.find(c, exact + 1), t.find(c, replaced + 1)

            # If there are no character matches, mark them as end index
            if exactNext == -1:
                exactNext = m
            if replacedNext == -1:
                replacedNext = m
            
            # To replace, either replace this character, or continue from replaced index
            replaced = min(exact + 1, replacedNext)

            # And update the exact match index too
            exact = exactNext

            # If neither choice can match the current prefix
            if replaced == m:
                # Then s cannot become a subsequence of t
                return False
        
        # Otherwise, if the loop terminates, s can become a subsequence of t
        return True
