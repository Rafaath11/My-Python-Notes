# Division is decimal by default.
# Where as most other languages use int divisions.
print(5 / 2)

# Double slash rounds down.
print(5 // 2)

# CAREFUL: most languages round towards 0 by default.
# SO negative numbers will round down.
print(-3 // 2)
# This gives us -2 whereas most languages gives us -1.

# A workaround for rounding towards zero is to use deciaml division
# And then convert to int.
print(int(-3 / 2))


# Modulo (Modding) is similar to most languages.
print(10 % 3)

  # Except for negative values.
print(-10 % 3)

# TO be consistent with other languages modulo
# method -1 
modulo = abs(-10) % 3
print("mod =",modulo)

# method -2 (best)
import math
print(f"Modulo of -10 % 3: {math.fmod(-10,3)}")


# More math helpers
print(math.floor(3 / 2))
print(math.ceil(3 / 2))
print(math.sqrt(2))
print(math.pow(2,3)) # 2 raised to the power of 3.

# Max / Min Int
float("inf") #float maximum infinity
float("-inf") #float minimum infinity


# Python numbers are infinite so they never overflow.
import math
print(math.pow(2, 200))

# But still less than infinity
print(math.pow(2, 200) < float("inf"))