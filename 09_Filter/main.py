#!/usr/bin/env python3

# Filter Function
# Filter(func, iterables)
# Returns true if it matches the filter

numbers = list(range(1, 101))


def is_prime(x):
    for i in range(2, x):
        # check if any number is prime
        if x % i == 0:
            return False
    return True


print(numbers)

# get all the prime numbers in numbers
f = filter(is_prime, numbers)

print(list(f))
