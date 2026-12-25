# Author: Runar Fosse
# Time complexity: O(1)
# Space complexity: O(1)

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # Using mathematical deduction

        # If we press no buttons, we are left in our starting state
        if presses == 0:
            return 1
        
        # If we only have 1 bulb, after presses it is either on or off
        if n == 1:
            return 2
        
        # If we only have 2 bulbs, the number of presses decides the number of states
        if n == 2:
            return 3 if presses == 1 else 4
        
        # And for more than 2 bulbs, if we only press 1 button, we can reach 4 states
        if presses == 1:
            return 4
        
        # Otherwise, 2 presses gives us 7 possible states, with any more giving 8
        return 7 if presses == 2 else 8


# From the given button configurations, we can deduce some rules:

# Firstly, any button applied twice in a row gives the same initial state:
# I = x * x

# Secondly, flipping 2 and 3, in any order, gives the same result as just flipping 1:
# 1 = 2 * 3 = 3 * 2

# Thirdly, flipping 2 and then 1 will flip all bulbs as if we'd just flipped 3,
# (and the opposite as well holds for 3 to 2):
# 3 = 2 * 1 = 1 * 2
# 2 = 3 * 1 = 1 * 3

# Fourthly, as an extension to the first rule, flipping any button twice
# undoes the first flip of that same button:
# y = x * y * x
# y1 * y2 = x * y1 * x * y2

# Fifthly, all the buttons are commutative, meaning that their order doesn't matter:
# a * b = b * a

# Sixthly, if there are few bulbs, some buttons are equivalent:
# For 1 bulb: 1 = 3 = 4,      2 = I
# For 2 bulbs: 3 = 4,         1 = 1, 2 = 2


# Additionally, before beginning our deduction, we see that if the number of presses
# is 0, then the state will remain identical. That is, it will be 1!


# These rules bring some observations!
# First of all, we only have 4 buttons. If flipping the same button twice undoes it,
# then the number of unique results from button presses come from at most 4 presses!

# Let's go through practically:
# A simpler example, with 2 buttons, and 1 press:
# = 1, 2          (trivially)
# vs 2 presses:
# 1 * 1, 1 * 2, 2 * 1, 2 * 2 
# -> I, 1 * 2, 2 * 1, I 
# = I, 1 * 2
# vs 3 presses:
# 1 * 1 * 1, 1 * 1 * 2, 1 * 2 * 1, 1 * 2 * 2, 2 * 1 * 1, 2 * 1 * 2, 2 * 2 * 1, 2 * 2 * 2
# -> 1, 2, 2, 1, 2, 1, 1, 2 
# = 1, 2
# vs 4 presses:
# 1^4, 1^3 * 2, 1^2 * 2 * 1, 1^2 * 2^2, 1 * 2 * 1^2, 1 * 2 * 1 * 2, 1 * 2^2 * 1, 1 * 2^3,
# 2 * 1^3, 2 * 1^2 * 2, 2 * 1 * 2 * 1, 2 * 1 * 2^2, 2^2 * 1^2. 2^2 * 1 * 2, 2^3 * 1, 2^4
# -> I, 1 * 2, 2 * 1, I, 1 * 2, I, I, 1 * 2, 2 * 1, I, I, 2 * 1, I, 1 * 2, 2 * 1, I 
# = I, 1 * 2

# Not only have we found the upper bound of button presses for all possible bulb results,
# however we can also see that the number of results seem modular given the different
# buttons! For 2 buttons:   1 press = 3 presses   (mod 2)
#                           2 presses = 4 presses (mod 2)

# Generalizing this to the number of presses, we see that, for 2 buttons, given
# initial presses m, we have that:
#     m = 0 -> k = 0
# otherwise -> k = ((m - 1) % 2) + 1

# Now, let's look at an example with 3 buttons:
# (utilizing the commutativity rule, so we only look at unique combinations)
# (also ignoring our second and third rule, those eliminations are used later)
# 1 press:
# = 1, 2, 3
# 2 presses:
# 1 * 1, 1 * 2, 1 * 3, 2 * 2, 2 * 3, 3 * 3
# -> I, 1 * 2, 1 * 3, I, 2 * 3, I
# = I, 1 * 2, 1 * 3, 2 * 3
# 3 presses:
# 1 * 1 * 1, 1 * 1 * 2, 1 * 1 * 3, 1 * 2 * 2, 1 * 2 * 3, 1 * 3 * 3,
# 2 * 2 * 2, 2 * 2 * 3, 2 * 3 * 3, 3 * 3 * 3
# -> 1, 2, 3, 1, 1 * 2 * 3, 1, 2, 3, 2, 3
# = 1, 2, 3, 1 * 2 * 3
# 4 presses:
# 1^4, 1^3 * 2, 1^3 * 3, 1^2 * 2^2, 1^2 * 2 * 3, 1^2 * 3^2, 1 * 2^3, 1 * 2^2 * 3,
# 1 * 2 * 3^2, 1 * 3^3, 2^4, 2^3 * 3, 2^2 * 3^2, 2 * 3^3, 3^4
# -> I, 1 * 2, 1 * 3, I, 2 * 3, I, 1 * 2, 1 * 3, 1 * 2, 1 * 3, I, 2 * 3, I, 2 * 3, I
# = I, 1 * 2, 1 * 3, 2 * 3
# 5 presses:
# 1^5, 1^4 * 2, 1^4 * 3, 1^3 * 2^2, 1^3 * 2 * 3, 1^3 * 3^2, 1^2 * 2^3, 1^2 * 2^2 * 3,
# 1^2 * 2 * 3^2, 1^2 * 3^3, 1 * 2^4, 1 * 2^3 * 3, 1 * 2^2 * 3^2, 1 * 2 * 3^3, 1 * 3^4,
# 2^5, 2^4 * 3, 2^3 * 3^2, 2^2 * 3^3, 2 * 3^4, 3^5
# -> 1, 2, 3, 1, 1 * 2 * 3, 1, 2, 3, 2, 3, 1, 1 * 2 * 3, 1, 1 * 2 * 3, 1, 2, 3, 2, 3, 2, 3
# = 1, 2, 3, 1 * 2 * 3
# 6 presses:
# 1^6, 1^5 * 2, 1^5 * 3, 1^4 * 2^2, 1^4 * 2 * 3, 1^4 * 3^2, 1^3 * 2^3, 1^3 * 2^2 * 3,
# 1^3 * 2 * 3^2, 1^3 * 3^3, 1^2 * 2^4, 1^2 * 2^3 * 3, 1^2 * 2^2 * 3^2, 1^2 * 2 * 3^3,
# 1^2 * 3^4, 1 * 2^5, 1 * 2^4 * 3, 1 * 2^3 * 3^2, 1 * 2^2 * 3^3, 1 * 2 * 3^4, 1 * 3^5,
# 2^6, 2^5 * 3, 2^4 * 3^2, 2^3 * 3^3, 2^2 * 3^4, 2 * 3^5, 3^6
# -> I, 1 * 2, 1 * 3, I, 2 * 3, I, 1 * 2, 1 * 3, 1 * 2, 1 * 3, I, 2 * 3, I, 2 * 3, I,
#    1 * 2, 1 * 3, 1 * 2, 1 * 3, 1 * 2, 1 * 3, I, 2 * 3, I, 2 * 3, I, 2 * 3, I
# = I, 1 * 2, 1 * 3, 2 * 3

# As we can observe here, there are 3 different results!
# 1 for uniquely 1 press. And 2 for the remaining, going back and forth in a period of 2!
# Additionally, we see that, for a repeating pattern at press i, it is equal to:
# 1 * (i - 1),          giving the recurrence:
# i = 1 * (i - 1),          with base case:
# 2 = { I, 1 * 2, 1 * 3, 2 * 3 }    and trivial base case:
# 1 = { 1, 2, 3 }

# Applying this thought to the case with 2 buttons, we see that:
# i = 1 * (i - 1),          with base case:
# 1 = { 1, 2 }

# Interestingly, the base case for 2 buttons, the trivial base case is the 
# recurrence base case. I.e., the base case of the recurrence is offset with 1 for
# 3 buttons compared to for 2 buttons.

# We assume that this holds for 4 buttons as well, where it would make sense that
# the recurrence base case is offset by 2 instead!

# Let's write out these base cases:
# 1 press (trivial base case):
# = 1, 2, 3, 4
# 2 presses (1st assumed base case):
# 1 * 1, 1 * 2, 1 * 3, 1 * 4, 2 * 2, 2 * 3, 2 * 4, 3 * 3, 3 * 4, 4 * 4
# -> I, 1 * 2, 1 * 3, 1 * 4, I, 2 * 3, 2 * 4, I, 3 * 4, I
# = I, 1 * 2, 1 * 3, 1 * 4, 2 * 3, 2 * 4, 3 * 4
# 3 presses (2nd assumed base case):
# 1^3, 1^2 * 2, 1^2 * 3, 1^2 * 4, 1 * 2^2, 1 * 2 * 3, 1 * 2 * 4, 1 * 3^2, 1 * 3 * 4,
# 1 * 4^2, 2^3, 2^2 * 3, 2^2 * 4, 2 * 3^2, 2 * 3 * 4, 2 * 4^2, 3^3, 3^2 * 4, 3 * 4^2, 4^3
# -> 1, 2, 3, 4, 1, 1 * 2 * 3, 1 * 2 * 4, 1, 1 * 3 * 4, 1, 2, 3, 4, 2, 2 * 3 * 4,
#    2, 3, 4, 3, 4
# = 1, 2, 3, 4, 1 * 2 * 3, 1 * 2 * 4, 1 * 3 * 4, 2 * 3 * 4
# 4 presses (1st assumed recurrence step):
# 1^4, 1^3 * 2, 1^3 * 3, 1^3 * 4, 1^2 * 2^2, 1^2 * 2 * 3, 1^2 * 2 * 4, 1^2 * 3^2,
# 1^2 * 3 * 4, 1^2 * 4^2, 1 * 2^3, 1 * 2^2 * 3, 1 * 2^2 * 4, 1 * 2 * 3^2, 1 * 2 * 3 * 4,
# 1 * 2 * 4^2, 1 * 3^3, 1 * 3^2 * 4, 1 * 3 * 4^2, 1 * 4^3, 2^4, 2^3 * 3, 2^3 * 4,
# 2^2 * 3^2, 2^2 * 3 * 4, 2^2 * 4^2, 2 * 3^3, 2 * 3^2 * 4, 2 * 3 * 4^2, 2 * 4^3,
# 3^4, 3^3 * 4, 3^2 * 4^2, 3 * 4^3, 4^4
# -> I, 1 * 2, 1 * 3, 1 * 4, I, 2 * 3, 2 * 4, I, 3 * 4, I, 1 * 2, 1 * 3, 1 * 4, 1 * 2,
#    1 * 2 * 3 * 4, 1 * 2, 1 * 3, 1 * 4, 1 * 3, 1 * 4, I, 2 * 3, 2 * 4, I, 3 * 4, I,
#    2 * 3, 2 * 4, 2 * 3, 2 * 4, I, 3 * 4, I, 3 * 4, I
# = I, 1 * 2, 1 * 3, 1 * 4, 2 * 3, 2 * 4, 3 * 4, 1 * 2 * 3 * 4

# which holds! Therefore, we can generalize the recurrence for 4 buttons:
# Base cases:
# 1 = { 1, 2, 3, 4 }
# 2 = { I, 1 * 2, 1 * 3, 1 * 4, 2 * 3, 2 * 4, 3 * 4 }
# 3 = { 1, 2, 3, 4, 1 * 2 * 3, 1 * 2 * 4, 1 * 3 * 4, 2 * 3 * 4 }
# Recurrence:
# i = 1 * (i - 1)

# We can also apply rules 2 and 3, to get the cleaner formulation:
# Base cases:
# 1 = { 1, 2, 3, 4 }
# 2 = { I, 1, 2, 3, 1 * 4, 2 * 4, 3 * 4 }
# 3 = { I, 1, 2, 3, 4, 1 * 4, 2 * 4, 3 * 4 }
# Recurrence:
# i = 1 * (i - 1)


# Now, noted in our sixth rule, a smaller amount of bulbs changes our
# effective number of buttons. This gives 2 other recurrences:

# For 1 bulb:
# Base cases:
# 1 = { 1, 2, 3, 4 } = { 1, I, 1, 1 } = { I, 1 }
# 2 = { I, 1, 2, 3, 1 * 4, 2 * 4, 3 * 4 } = { I, 1, I, 1, 1 * 1, I * 1, 1 * 1}
#   = { I, 1, I, 1, I, 1, I }             = { I, 1 }
# 3 = { I, 1, 2, 3, 4, 1 * 4, 2 * 4, 3 * 4 } = { I, 1, I, 1, 1, 1 * 1, I * 1, 1 * 1 }
#   = { I, 1, I, 1, 1, I, 1, I }             = { I, 1 }
# Recurrence:
# i = 1 * (i - 1)

# For 2 bulbs:
# Base cases:
# 1 = { 1, 2, 3, 4 } = { 1, 2, 3, 3 } = { 1, 2, 3 }
# 2 = { I, 1, 2, 3, 1 * 4, 2 * 4, 3 * 4 } = { I, 1, 2, 3, 1 * 3, 2 * 3, 3 * 3}
#   = { I, 1, 2, 3, 2, 1, I }             = { I, 1, 2, 3 }
# 3 = { I, 1, 2, 3, 4, 1 * 4, 2 * 4, 3 * 4 } = { I, 1, 2, 3, 3, 1 * 3, 2 * 3, 3 * 3 }
#   = { I, 1, 2, 3, 3, 2, 1, I }             = { I, 1, 2, 3 }
# Recurrence:
# i = 1 * (i - 1)


# For this problem, we only care about the number of unique different possible light
# bulb statuses, given 4 buttons, n bulbs and k presses. This simplifies our 
# recurrences a lot, actually reducing them directly into an if-statement!

# Firstly, for 0 presses, all bulbs have result = 1.

# For 1 bulb:
# Base cases:
# 1 = 2
# 2 = 2
# 3 = 2
# Recurrence:
# i = 1 * (i - 1) = (i - 1) = 2
# Giving:
# 2

# For 2 bulbs:
# Base cases:
# 1 = 3
# 2 = 4
# 3 = 4
# Recurrence:
# i = 1 * (i - 1) = (i - 1) = 4
# Giving:
# 3 if k == 1 else 4

# And last, for more than 2 bulbs:
# Base cases:
# 1 = 4
# 2 = 7
# 3 = 8
# Recurrence:
# i = 1 * (i - 1) = (i - 1) = 8
# Giving:
# 4 if k == 1 else (7 if k == 2 else 8)

# Proving that the recurrence holds for all i is a simple proof by induction,
# with the induction step following directly from the fifth rule!