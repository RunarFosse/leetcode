# Author: Runar Fosse
# Time complexity: O(n * ceil(m / w))
# Space complexity: O(ceil(m / w))

# where w is machine word size

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        # Using Shift-And
        m = len(sub)

        # For Shift-And, encode characters as bits
        masks = defaultdict(int)
        for i, c in enumerate(sub):
            masks[c] |= 1 << i

        # Also, add each replacement to each encoding
        original = masks.copy()
        for old, new in mappings:
            masks[new] |= original[old]

        # Then iterate the string, using Shift-And to match prefixes in parallel
        state, target = 0, 1 << (m - 1)
        for c in s:
            state = ((state << 1) | 1) & masks[c]

            # If we've matched until the last character of sub
            if state & target:
                # Then we can make sub a substring of s after replacements
                return True
        
        # Otherwise, if the loop terminates, we cannot match sub after replacements
        return False
