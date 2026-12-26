# Author: Runar Fosse
# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # Store light bulb states as bits
        lights = 0

        # Then, iterate the given bulbs
        for bulb in bulbs:
            # Toggling the bit of the given bulb
            lights ^= 1 << (bulb - 1)
        
        # Finally, extract the set bits in ascending order
        on = []
        while lights:
            # By getting the first light that is on
            light = lights & (~lights + 1)
            
            # Turning it off
            lights ^= light

            # And storing it
            position = light.bit_length()
            on.append(position)

        # Returning the light bulbs that are on in the end, sorted in ascending order
        return on
