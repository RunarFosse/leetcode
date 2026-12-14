# Author: Runar Fosse
# Time complexity: O(mn)
# Space complexity: O(n)

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        # Using dynamic programming
        m, n = len(grid), len(grid[0])

        # Initialize the DP array
        opt = [[0] * n, [0] * n]

        # And iterate the grid, counting every pyramid found
        pyramids = 0
        for i in range(1, m):
            temp = [[0] * n, [0] * n]
            for j in range(1, n - 1):
                # Compute inverse and non-inverse at the same time
                if grid[i][j] and grid[i - 1][j - 1] and grid[i - 1][j] and grid[i - 1][j + 1]:
                    temp[0][j] = 1 + min(opt[0][j - 1], opt[0][j], opt[0][j + 1])
                    pyramids += temp[0][j]
                
                if grid[m - i - 1][j] and grid[m - i][j - 1] and grid[m - i][j] and grid[m - i][j + 1]:
                    temp[1][j] = 1 + min(opt[1][j - 1], opt[1][j], opt[1][j + 1])
                    pyramids += temp[1][j]
            
            # And override the current DP array iteration
            opt = temp
        
        # Finally, return the total number of fertile pyramids
        return pyramids


# opt(i, j, inverse) - The number of (possibly inverse) pyramids with (i, j) as its apex.

# Base case:
# opt(i, j, inverse) = 0

# Recurrency:
# opt(i, j, inverse) = pyramids if grid[i][j] and left and middle and right else 0
#          where left = grid[i + 1][j - 1] if not inverse else grid[i - 1][j - 1]
#                middle = grid[i + 1][j] if not inverse else grid[i - 1][j]
#                right = grid[i + 1][j + 1] if not inverse else grid[i - 1][j + 1]
#                pyramids = 1 + (min(
#                               opt(i + 1, j - 1, inverse), 
#                               opt(i + 1, j, inverse),
#                               opt(i + 1, j + 1, inverse)
#                           ) if not inverse else min(
#                               opt(i - 1, j - 1, inverse), 
#                               opt(i - 1, j, inverse),
#                               opt(i - 1, j + 1, inverse)
#                           ))

# No. states = m * n * 2
# Time complexity per state -> O(1)
# Total time complexity => O(mn)

# By using iterative, bottom-up dynamic programming, we can reduce the
# total space complexity to O(n)!