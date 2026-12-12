
# User-defined Mathematics Module

def factorial(n):
    """Calculate the factorial of a number."""

    if n < 0:
        return "Factorial is not defined for negative numbers."

    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


def is_prime(n):
    """Check whether a number is prime."""

    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def reverse_number(n):
    """Reverse the digits of a number."""

    sign = -1 if n < 0 else 1
    n = abs(n)
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    return sign * reverse
