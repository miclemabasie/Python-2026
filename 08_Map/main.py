#!/usr/bin/env python3

# Map
# looping withoud a loop
# aps functions calls to a collection of items
# map(func, iterables)


names = ["Miclem", "Abasie", "John", "Ikom", "Bryan", "Markus"]

len_names = map(lambda x: len(x), names)

print(list(len_names))
