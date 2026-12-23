# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)

        # Store the last occurrence of each character
        last = [-1] * 26
        indexOf = lambda c: ord(c) - ord("a")

        # Iterate the string
        appeal = 0
        for i, c in enumerate(s):
            # Count possible starting indices after the previous occurrence
            # of this character, up to and including the current index
            starts = i - last[indexOf(c)]

            # Count possible ending indices at or after the current index
            ends = n - i

            # Each such substring has the first occurrence of c at the current index
            appeal += starts * ends

            # At last, update the last occurrence of this character
            last[indexOf(c)] = i

        # Finally, return the total appeal of all substrings
        return appeal
