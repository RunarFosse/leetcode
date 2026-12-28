# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def minLights(self, lights: List[int]) -> int:
        # Using greedy

        # Track the rightmost illuminated road
        right = -1

        # Iterate the lights from the left
        additional = 0
        for i, light in enumerate(lights):
            # If we encounter a light
            if light > 0:
                # Remove any redundant additional bulbs
                while additional and lights[additional - 1] >= i - light:
                    additional -= 1
                
                # And update the rightmost lit road
                right = max(i + light, right)
                continue
            
            # Otherwise, if the road is unlit
            if i > right:
                # Greedily install a bulb, storing its first illuminated road position
                lights[additional] = i
                additional += 1

                # And carry that light rightwards
                right = i + 2
        
        # Finally, return the number of additional lights installed
        return additional


# Each additionally installed light bulb lights up three inlit positions.
# We can therefore easily compute the number of lights we need to illuminate the
# road by finding each sequence of unlit road, and greedily filling them with lights!