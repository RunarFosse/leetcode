# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Using greedy
        n = len(s)

        # Count the frequency of each character
        frequencies = [0] * 26
        indexOf = lambda c: ord(c) - ord("a")
        for c in s:
            frequencies[indexOf(c)] += 1
        
        # Sort the frequencies in descending order
        frequencies.sort(reverse=True)

        # Count the k most frequent characters
        frequents = sum(frequencies[:k])

        # And delete all others
        return n - frequents
