# Author: Runar Fosse
# Time complexity: O(mn)
# Space complexity: O(mn)

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        # Using dynamic programming
        self.m, self.n = len(s1), len(s2)
        self.s1, self.s2 = s1, s2

        # Return whether s1 and s2 possibly are equal, given 0 initial wildcards
        return self.opt(0, 0, 0)
    
    @functools.cache
    def opt(self, i: int, j: int, k: int) -> bool:
        # Base case
        if i == self.m and j == self.n and k == 0:
            return True

        # If s1's next character is a digit
        if i < self.m and self.s1[i].isnumeric():
            # Compute all possible numbers starting at this digit
            index, nums = i, []
            while index < self.m and self.s1[index].isnumeric():
                digit = int(self.s1[index])
                nums.append(digit + 10 * (nums[-1] if nums else 0))
                index += 1
            
            # And return if any creates a valid encoding making s1 and s2 match
            return any(self.opt(i + a + 1, j, k + num) for a, num in enumerate(nums))
        
        # If s2's next character is a digit
        if j < self.n and self.s2[j].isnumeric():
            # Compute all possible numbers starting at this digit
            index, nums = j, []
            while index < self.n and self.s2[index].isnumeric():
                digit = int(self.s2[index])
                nums.append(digit + 10 * (nums[-1] if nums else 0))
                index += 1
            
            # And return if any creates a valid encoding making s1 and s2 match
            return any(self.opt(i, j + a + 1, k - num) for a, num in enumerate(nums))

        # Match any remaining wildcard against the opposing character
        if k > 0 and j < self.n:
            return self.opt(i, j + 1, k - 1)
        if k < 0 and i < self.m:
            return self.opt(i + 1, j, k + 1)
        
        # If we don't, check that the next character in both strings match
        if k == 0 and i < self.m and j < self.n:
            if self.s1[i] != self.s2[j]:
                return False
            
            # And continue with the remaining substrings
            return self.opt(i + 1, j + 1, 0)
        
        # Otherwise, this substring of s1 and s2 cannot possibly be equal
        return False


# opt(i, j, k) - Whether the substring s1[i:] possibly equals s2[j:], given k unmatched
#                wildcard characters from prior (positive from s1, negative from s2).

# Base case:
# opt(m, n, 0) = True

# Recurrency:
# opt(i, j, k) | i < m and isDigit(c1) = any(opt(i', j, k + num) for (num, i') in nums1)
#              | j < n and isDigit(c2) = any(opt(i, j', k - num) for (num, j') in nums2)
#              | k > 0 and j < n = opt(i, j + 1, k - 1)
#              | k < 0 and i < m = opt(i + 1, j, k + 1)
#              | k == 0 and i < m and j < n = (c1 == c2) and opt(i + 1, j + 1, 0)
#              | otherwise = False
#  where c1, c2 = s1[i], s2[j]
#        nums1 = [(int(s1[i:i']), i') for i' in [i+1..m] while isDigit(s1[i' - 1])]
#        nums2 = [(int(s2[j:j']), j') for j' in [j+1..n] while isDigit(s2[j' - 1])]

# No. states = m * n * K        (where K is the maximum number of unmatched wildcards)
#                           (in this problem, K is upper-bounded by 999)
# Time complexity per state -> O(log(K)) => O(1)        (given bounded K)
# Total time complexity -> O(mn)