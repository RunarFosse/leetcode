# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def greatestLetter(self, s: str) -> str:
        # Store frequency of lowercase and uppercase characters
        frequencies = [[0, 0] for _ in range(26)]
        indexOf = lambda c: ord(c) - (ord("a") if c.islower() else ord("A"))
        for c in s:
            frequencies[indexOf(c)][0 if c.islower() else 1] += 1
        
        # Find the letters appearing in both upper and lower case
        letters = [chr(i + ord("A")) for i, freq in enumerate(frequencies) if all(freq)]

        # Finally returning the greatest character appearing in both cases
        return letters[-1] if letters else ""
