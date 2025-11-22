"""5.	Design a module math_utils.py with functions:
factorial(n)
is_prime(n)
gcd(a,b)
Include exception handling for invalid or negative inputs.Import and test these
 functions from another script.
Concepts: Loops, recursion, functions, input validation."""

# math_utils.py

def factorial(n):
    if not isinstance(n, int):
        raise TypeError("Factorial is only defined for integers.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def is_prime(n):
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Negative numbers cannot be prime.")
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def gcd(a, b):
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("GCD inputs must be integers.")

    if a < 0 or b < 0:
        raise ValueError("GCD is not defined for negative numbers.")

    # Euclidean algorithm
    while b != 0:
        a, b = b, a % b
    return a