# Author: Runar Fosse
# Time complexity: O(1)
# Space complexity: O(1)

class Solution:
    def trafficSignal(self, timer: int) -> str:
        # If the timer is exactly zero, signal should be green
        if timer == 0:
            return "Green"
        
        # If the timer is exactly thirty, signal should be orange
        if timer == 30:
            return "Orange"
        
        # If the timer is between 30 and 90, inclusive, signal should be red
        if 30 < timer <= 90:
            return "Red"
        
        # Otherwise, the signal is invalid
        return "Invalid"
