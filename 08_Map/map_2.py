#!/usr/bin/env python3

firstnames = ["Apple", "Chocolate", "Fudge", "Pizza"]
lastnames = ["Pie", "Cake", "Brownies", "Croisant"]


def merge(firstname, lastname):
    # construct a fullname
    fullname = f"{firstname} {lastname}"
    return fullname


x = map(merge, firstnames, lastnames)

print(list(x))


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def doall(func, numbers):
    if len(numbers) < 2:
        numbers = [0, 1]
    value = func(numbers[0], numbers[1])
    return value


f = (add, subtract, multiply, divide)
v = [[5, 3]]
n = list(v) * len(f)

d = map(doall, f, n)

print(list(d))
