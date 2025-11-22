# test_math_utils.py

import math_utils

try:
    print("Factorial of 5:", math_utils.factorial(5))
except Exception as e:
    print("Error:", e)

try:
    print("Is 17 prime?", math_utils.is_prime(17))
except Exception as e:
    print("Error:", e)

try:
    print("GCD of 24 and 36:", math_utils.gcd(24, 36))
except Exception as e:
    print("Error:", e)